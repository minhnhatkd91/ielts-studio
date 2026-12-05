"""FastAPI server for IELTS AI Studio — Local & Public Multi-User Cloud Edition."""

from __future__ import annotations

import contextlib
import hashlib
import hmac
import json
import time
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, File, Form, HTTPException, Request, Response, UploadFile
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.bank_data.foundation_bank import (
    COLLOCATION_EXERCISES,
    DICTATION_EXERCISES,
    ERROR_FIX_EXERCISES,
    ROADMAP_10W,
    ROADMAP_55,
    TRANSLATE_EXERCISES,
)
from app.bank_data.grammar_lessons import GRAMMAR_LESSONS
from app.bank_data.microskills_bank import MICROSKILLS_LESSONS
from app.bank_data.pronunciation_bank import PART1_DRILLS, PRONUNCIATION_LESSONS
from app.bank_data.vocab_topics_bank import VOCAB_TOPICS
from app.bank_worker import BankWorker
from app.config import (
    APP_DIR,
    AUDIO_DIR,
    AVAILABLE_MODELS,
    get_ai_daily_limit,
    is_public_mode,
    load_api_key,
    load_model_name,
    save_api_key,
    save_model_name,
)
from app.database import (
    add_rich_vocab,
    add_vocab,
    add_xp,
    apply_roadmap_55_if_empty,
    audio_file_exists,
    authenticate_user,
    bank_add,
    bank_by_seed_keys,
    persist_exam_attempt,
    bank_get,
    bank_list,
    bank_pick,
    bank_stats,
    change_user_password,
    consume_ai_quota,
    count_users,
    delete_vocab,
    get_ai_usage_today,
    get_card_memory,
    get_dashboard_data,
    get_foundation_done,
    get_grammar_checklists,
    get_growth_status,
    get_lesson_stars,
    get_or_create_session_secret,
    get_prefetch_enabled,
    get_prefetch_target,
    get_profile,
    get_study_notes,
    get_submission_by_id,
    get_submissions,
    get_user_by_id,
    get_weekly_activity,
    init_db,
    is_postgres,
    list_rich_vocab,
    mark_foundation_done,
    payload_has_audio,
    record_submission,
    register_user,
    review_vocab_srs,
    save_placement_result,
    save_study_notes,
    seed_bank_if_needed,
    set_card_memory,
    set_lesson_stars,
    set_prefetch_settings,
    set_user_roadmap_preset,
    toggle_grammar_checklist,
    toggle_roadmap_task,
    toggle_vocab_mastered,
    update_profile_settings,
    GROWTH_STAGES,
)
from app.gemini_ielts import IeltsGeminiEngine, estimate_objective_band
from app.seed_bank import SEED_ITEMS
from app.practice_exam import exam_listening_keys, exam_paper, mark_exam

STATIC_DIR = APP_DIR / "static"
SESSION_COOKIE = "ielts_session"
LOGOUT_FLAG_COOKIE = "ielts_local_guest"
SESSION_TTL_SECONDS = 30 * 24 * 3600

init_db()
seed_bank_if_needed(SEED_ITEMS)
apply_roadmap_55_if_empty(ROADMAP_10W, user_id=1)
engine = IeltsGeminiEngine()
bank_worker = BankWorker(engine)


@contextlib.asynccontextmanager
async def lifespan(_app: FastAPI):
    bank_worker.start()
    try:
        yield
    finally:
        bank_worker.stop()


app = FastAPI(title="IELTS AI Studio", version="3.0.0", lifespan=lifespan)
app.add_middleware(GZipMiddleware, minimum_size=800)


@app.middleware("http")
async def _versioned_static_cache(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/static/") and "v" in request.query_params and response.status_code == 200:
        response.headers.setdefault("Cache-Control", "public, max-age=86400")
    return response


if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# ------------------------------------------------------------------ Signed Session Cookie Auth


def _sign_session(user_id: int) -> str:
    exp = int(time.time()) + SESSION_TTL_SECONDS
    body = f"{user_id}.{exp}"
    secret = get_or_create_session_secret().encode("utf-8")
    sig = hmac.new(secret, body.encode("ascii"), hashlib.sha256).hexdigest()
    return f"{body}.{sig}"


def _verify_session(token: str | None) -> int | None:
    if not token:
        return None
    parts = token.split(".")
    if len(parts) != 3:
        return None
    uid_str, exp_str, sig = parts
    try:
        uid = int(uid_str)
        exp = int(exp_str)
    except ValueError:
        return None
    if exp < int(time.time()):
        return None
    body = f"{uid}.{exp}"
    secret = get_or_create_session_secret().encode("utf-8")
    expected = hmac.new(secret, body.encode("ascii"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    return uid


def _is_https_request(request: Request) -> bool:
    proto = (request.headers.get("x-forwarded-proto") or request.url.scheme or "").lower()
    return proto == "https"


def _set_session_cookie(response: Response, request: Request, user_id: int) -> None:
    is_https = _is_https_request(request)
    response.set_cookie(
        key=SESSION_COOKIE,
        value=_sign_session(user_id),
        httponly=True,
        samesite="none" if is_https else "lax",
        secure=is_https,
        max_age=SESSION_TTL_SECONDS,
        path="/",
    )
    response.delete_cookie(LOGOUT_FLAG_COOKIE, path="/")


def get_optional_user(request: Request) -> dict[str, Any] | None:
    token = request.cookies.get(SESSION_COOKIE)
    uid = _verify_session(token)
    if uid is not None:
        user = get_user_by_id(uid)
        if user:
            return user
    # In local desktop mode, auto-sign into owner account #1 unless user explicitly signed out to test guest/switch
    if not is_public_mode() and request.cookies.get(LOGOUT_FLAG_COOKIE) != "1":
        return get_user_by_id(1)
    return None


def require_user(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Vui lòng đăng nhập hoặc tạo tài khoản miễn phí để lưu tiến độ cá nhân và sử dụng tính năng này.",
        )
    return user


def require_admin(user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    if not user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Chỉ quản trị viên mới có quyền thay đổi cấu hình hệ thống.")
    return user


def _check_ai_access(user: dict[str, Any]) -> None:
    if not engine.has_api_key:
        if is_public_mode() and not user.get("is_admin"):
            raise HTTPException(
                status_code=503,
                detail="Tính năng chấm bài AI đang tạm bảo trì. Bạn vẫn học bình thường 16 bài Ngữ pháp, 280 Flashcard, 6 bài Phát âm, 8 bài Kỹ năng và Kho đề có sẵn!",
            )
        raise HTTPException(
            status_code=400,
            detail="Chưa có GEMINI_API_KEY. Quản trị viên cần thiết lập biến môi trường GEMINI_API_KEY hoặc nhập trong ⚙ Cài đặt.",
        )
    limit = get_ai_daily_limit()
    allowed, used, cap = consume_ai_quota(user["id"], bool(user.get("is_admin")), limit)
    if not allowed:
        raise HTTPException(
            status_code=429,
            detail=(
                f"Bạn đã dùng hết {used}/{cap} lượt chấm AI miễn phí trong ngày hôm nay. "
                "Ngày mai lượt sẽ tự làm mới — lúc này bạn vẫn học không giới hạn 16 bài Ngữ pháp, 280 Flashcard, Phát âm & Kho đề nhé!"
            ),
        )


def _guest_weekly_activity() -> list[dict[str, Any]]:
    import datetime

    today = datetime.date.today()
    monday = today - datetime.timedelta(days=today.weekday())
    labels = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
    return [
        {
            "label": label,
            "date": (monday + datetime.timedelta(days=idx)).isoformat(),
            "active": False,
            "is_today": (monday + datetime.timedelta(days=idx)) == today,
        }
        for idx, label in enumerate(labels)
    ]


# ------------------------------------------------------------------ Request Models


class RegisterPayload(BaseModel):
    username: str
    password: str
    name: str = ""
    exam_type: str = "Academic"
    target_band: float = 5.5


class LoginPayload(BaseModel):
    username: str
    password: str


class ChangePasswordPayload(BaseModel):
    current_password: str = ""
    new_password: str


class SettingsPayload(BaseModel):
    api_key: str | None = None
    model: str | None = None
    name: str | None = None
    exam_type: str | None = None
    target_band: float | None = None
    prefetch_enabled: bool | None = None


class RoadmapTogglePayload(BaseModel):
    task_id: str
    done: bool


class RoadmapPresetPayload(BaseModel):
    preset: str = "10w"  # "10w" | "6w"


class PlacementGeneratePayload(BaseModel):
    exam_type: str | None = None
    mode: str = "bank"


class PlacementEvaluatePayload(BaseModel):
    test_data: dict[str, Any]
    listening_answers: dict[str, str] = Field(default_factory=dict)
    reading_answers: dict[str, str] = Field(default_factory=dict)
    writing_answer: str = ""
    speaking_transcript: str = ""


class ListeningGeneratePayload(BaseModel):
    part: str = "Part 1"
    topic: str = ""
    mode: str = "bank"


class ListeningGradePayload(BaseModel):
    exercise: dict[str, Any]
    answers: dict[str, str] = Field(default_factory=dict)


class ReadingGeneratePayload(BaseModel):
    topic: str = ""
    custom_passage: str = ""
    mode: str = "bank"


class ReadingGradePayload(BaseModel):
    exercise: dict[str, Any]
    answers: dict[str, str] = Field(default_factory=dict)


class WritingGeneratePayload(BaseModel):
    task_type: str = "Task 2"
    topic: str = ""
    mode: str = "bank"


class SpeakingGeneratePayload(BaseModel):
    part: str = "Part 1"
    topic: str = ""
    mode: str = "bank"


class SpeakingGradePayload(BaseModel):
    part: str = "Part 1"
    topic: str = ""
    prompt_summary: str
    transcript: str


class TtsPayload(BaseModel):
    text: str
    voice: str = "Kore"
    style: str = "clear British IELTS voice, natural pace"


class TutorChatPayload(BaseModel):
    message: str
    reset: bool = False


class VocabAddPayload(BaseModel):
    word: str
    ipa: str = ""
    meaning_vi: str = ""
    example: str = ""
    band_level: str = "5.5"
    source_skill: str = "Lộ trình"
    pos_vi: str = "COLLOCATION"
    usage_vi: str = ""
    examples: list[dict[str, str]] = Field(default_factory=list)


class VocabBulkPayload(BaseModel):
    raw_text: str


class LessonProgressPayload(BaseModel):
    lesson_id: str
    stars: int = 1


class CardMemoryPayload(BaseModel):
    card_id: str
    status: str


class StudyNotesPayload(BaseModel):
    notes: str


class VocabMasteredPayload(BaseModel):
    mastered: bool


class VocabReviewPayload(BaseModel):
    remembered: bool


class GrammarChecklistPayload(BaseModel):
    lesson_id: str
    index: int
    checked: bool


class ProductionCheckPayload(BaseModel):
    item_id: str = ""
    prompt_vi: str
    source_en: str = ""
    user_answer: str
    sample_en: str = ""
    focus_vi: str = ""


class PrefetchConfigPayload(BaseModel):
    enabled: bool | None = None
    target: int | None = None
    wake: bool = True


class BankBatchGeneratePayload(BaseModel):
    skill: str
    subtype: str = ""
    topic: str = ""


class FoundationCompletePayload(BaseModel):
    item_id: str
    done: bool = True


class TranslateCheckPayload(BaseModel):
    item_id: str = ""
    vi_text: str
    user_en: str
    sample_en: str = ""


# ------------------------------------------------------------------ Helpers


def _handle_gemini_error(exc: Exception) -> None:
    msg = str(exc)
    low = msg.lower()
    if "gemini_api_key" in low or "api key" in low or "401" in low or "403" in low:
        detail = (
            "Dịch vụ AI tạm thời không khả dụng. Vui lòng thử lại sau."
            if is_public_mode()
            else msg
        )
        raise HTTPException(status_code=400, detail=detail)
    if "location is not supported" in low or "user location" in low:
        raise HTTPException(
            status_code=503,
            detail="Máy chủ AI hiện tại bị Google giới hạn vùng IP. Vui lòng chạy trên region được hỗ trợ (như US Oregon) hoặc thử lại sau.",
        )
    if "429" in low or "rate limit" in low or "too_many_requests" in low or "quota" in low:
        raise HTTPException(
            status_code=429,
            detail=(
                "Hệ thống AI đang chạm giới hạn lượt gọi tạm thời. "
                "Bạn vẫn có thể học không giới hạn 16 bài Ngữ pháp, 280 Flashcard, 6 bài Phát âm, 8 bài Kỹ năng và Kho đề có sẵn!"
            ),
        )
    raise HTTPException(status_code=500, detail=f"Lỗi xử lý AI: {msg}")


def _decorate_bank_item(item: dict[str, Any], allow_audio_enqueue: bool = True) -> dict[str, Any]:
    bank_id = int(item["id"])
    skill = item["skill"]
    payload = dict(item["payload"])

    if skill in ("listening", "speaking"):
        if payload.get("audio_url") and not audio_file_exists(payload["audio_url"]):
            payload["audio_url"] = None
    elif skill == "placement":
        if (payload.get("listening") or {}).get("audio_url") and not audio_file_exists(
            payload["listening"]["audio_url"]
        ):
            payload["listening"]["audio_url"] = None
        if (payload.get("speaking") or {}).get("audio_url") and not audio_file_exists(
            payload["speaking"]["audio_url"]
        ):
            payload["speaking"]["audio_url"] = None

    needs_audio = skill in ("listening", "speaking", "placement") and not payload_has_audio(skill, payload)
    audio_pending = False
    if needs_audio and allow_audio_enqueue:
        audio_pending = bank_worker.enqueue_audio(bank_id)

    payload["bank_id"] = bank_id
    payload["bank_source"] = item.get("source", "seed")
    payload["bank_skill"] = skill
    payload["bank_subtype"] = item.get("subtype", "")
    payload["times_served"] = item.get("times_served", 1)
    payload["audio_pending"] = audio_pending
    return payload


def _pick_from_bank(skill: str, subtype: str = "", topic: str = "", allow_any_subtype: bool = False) -> dict[str, Any] | None:
    item = bank_pick(skill, subtype, topic=topic, unserved_only=True, allow_any_subtype=allow_any_subtype)
    if item is None:
        item = bank_pick(skill, subtype, topic=topic, unserved_only=False, allow_any_subtype=allow_any_subtype)
    return item


# ------------------------------------------------------------------ Auth Routes


@app.get("/api/auth/me")
def api_auth_me(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    limit = get_ai_daily_limit()
    if user:
        used = get_ai_usage_today(user["id"])
        return {
            "authenticated": True,
            "public_mode": is_public_mode(),
            "ai_available": engine.has_api_key,
            "user": {
                "id": user["id"],
                "username": user["username"],
                "name": user["name"],
                "is_admin": user["is_admin"],
                "exam_type": user["exam_type"],
                "target_band": user["target_band"],
            },
            "ai_usage": {"used": used, "limit": limit, "unlimited": bool(user["is_admin"])},
        }
    return {
        "authenticated": False,
        "public_mode": is_public_mode(),
        "ai_available": engine.has_api_key,
        "user": None,
        "ai_usage": {"used": 0, "limit": limit, "unlimited": False},
    }


@app.post("/api/auth/register")
def api_auth_register(payload: RegisterPayload, request: Request, response: Response) -> dict[str, Any]:
    try:
        user = register_user(
            username=payload.username,
            password=payload.password,
            display_name=payload.name,
            exam_type=payload.exam_type,
            target_band=payload.target_band,
            default_roadmap=ROADMAP_10W,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    _set_session_cookie(response, request, user["id"])
    return {
        "ok": True,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "name": user["name"],
            "is_admin": user["is_admin"],
            "exam_type": user["exam_type"],
            "target_band": user["target_band"],
        },
    }


@app.post("/api/auth/login")
def api_auth_login(payload: LoginPayload, request: Request, response: Response) -> dict[str, Any]:
    user = authenticate_user(payload.username, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Sai tên đăng nhập hoặc mật khẩu.")
    _set_session_cookie(response, request, user["id"])
    return {
        "ok": True,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "name": user["name"],
            "is_admin": user["is_admin"],
            "exam_type": user["exam_type"],
            "target_band": user["target_band"],
        },
    }


@app.post("/api/auth/logout")
def api_auth_logout(request: Request, response: Response) -> dict[str, Any]:
    is_https = _is_https_request(request)
    response.delete_cookie(
        SESSION_COOKIE,
        path="/",
        samesite="none" if is_https else "lax",
        secure=is_https,
    )
    if not is_public_mode():
        response.set_cookie(
            key=LOGOUT_FLAG_COOKIE,
            value="1",
            httponly=True,
            samesite="lax",
            max_age=3600 * 12,
            path="/",
        )
    return {"ok": True}


@app.post("/api/auth/local-admin")
def api_auth_local_admin(request: Request, response: Response) -> dict[str, Any]:
    """Quick return to local owner account #1; strictly forbidden in PUBLIC_MODE=1."""
    if is_public_mode():
        raise HTTPException(status_code=403, detail="Chỉ khả dụng ở chế độ máy cá nhân nội bộ.")
    admin = get_user_by_id(1)
    if not admin:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài khoản quản trị nội bộ.")
    _set_session_cookie(response, request, 1)
    return {"ok": True, "user": {"id": admin["id"], "username": admin["username"], "name": admin["name"], "is_admin": admin["is_admin"]}}


@app.post("/api/auth/change-password")
def api_auth_change_password(
    payload: ChangePasswordPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    try:
        change_user_password(user["id"], payload.current_password, payload.new_password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"ok": True}


# ------------------------------------------------------------------ Core & Dashboard Routes


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(
        str(STATIC_DIR / "index.html"),
        headers={"Cache-Control": "no-cache, no-store, must-revalidate", "Pragma": "no-cache"},
    )


@app.get("/api/health")
def health_check() -> dict[str, Any]:
    return {
        "status": "ok",
        "public_mode": is_public_mode(),
        "db_backend": "postgresql" if is_postgres() else "sqlite",
        "has_api_key": engine.has_api_key,
        "bank_total": bank_stats()["total"],
        "users_count": count_users(),
    }


@app.get("/api/audio/{filename}")
def serve_audio(filename: str) -> FileResponse:
    safe_name = Path(filename).name
    path = AUDIO_DIR / safe_name
    if not path.exists() or not path.is_file():
        raise HTTPException(status_code=404, detail="Không tìm thấy tệp âm thanh.")
    return FileResponse(str(path), media_type="audio/wav")


@app.get("/api/dashboard")
def api_dashboard(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    bstats = bank_stats()
    counts = {
        "grammar_lessons": len(GRAMMAR_LESSONS),
        "grammar_questions": sum(len(ls.get("quiz", [])) for ls in GRAMMAR_LESSONS),
        "grammar_production": sum(len(ls.get("production", [])) for ls in GRAMMAR_LESSONS),
        "vocab_topics": len(VOCAB_TOPICS),
        "vocab_cards": sum(len(t.get("cards", [])) for t in VOCAB_TOPICS),
        "pronunciation_lessons": len(PRONUNCIATION_LESSONS),
        "part1_drills": len(PART1_DRILLS),
        "microskills_lessons": len(MICROSKILLS_LESSONS),
        "bank_total": bstats["total"],
    }
    limit = get_ai_daily_limit()

    if user is None:
        return {
            "authenticated": False,
            "public_mode": is_public_mode(),
            "has_api_key": engine.has_api_key,
            "ai_usage": {"used": 0, "limit": limit, "unlimited": False},
            "profile": {
                "name": "Khách tham quan",
                "username": "",
                "is_admin": False,
                "exam_type": "Academic",
                "target_band": 5.5,
                "streak_days": 0,
                "diagnosis_summary": "Đăng nhập hoặc tạo tài khoản miễn phí để lưu tiến độ Chắc nền 10 tuần (hoặc Cấp tốc 6 tuần), XP, Sổ tay, lịch ôn SM-2 và chấm bài cùng AI!",
                "roadmap": ROADMAP_10W,
            },
            "stats": {"total_exercises": 0, "vocab_total": 0, "vocab_mastered": 0, "vocab_due": 0, "by_skill": {}},
            "progress_series": [],
            "recent_submissions": [],
            "bank_stats": bstats,
            "growth": {"xp": 0, "current": GROWTH_STAGES[0], "next": GROWTH_STAGES[1], "percent": 0, "stages": GROWTH_STAGES},
            "weekly_activity": _guest_weekly_activity(),
            "lesson_stars": {},
            "card_memory": {},
            "counts": counts,
        }

    uid = user["id"]
    data = get_dashboard_data(user_id=uid)
    data["authenticated"] = True
    data["public_mode"] = is_public_mode()
    data["has_api_key"] = engine.has_api_key
    data["ai_usage"] = {
        "used": get_ai_usage_today(uid),
        "limit": limit,
        "unlimited": bool(user.get("is_admin")),
    }
    data["bank_stats"] = bstats
    data["growth"] = get_growth_status(user_id=uid)
    data["weekly_activity"] = get_weekly_activity(user_id=uid)
    data["lesson_stars"] = get_lesson_stars(user_id=uid)
    data["card_memory"] = get_card_memory(user_id=uid)
    data["counts"] = counts
    if user.get("is_admin"):
        data["model"] = engine.model
        data["worker"] = bank_worker.status()
    return data


@app.get("/api/settings")
def api_get_settings(user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    uid = user["id"]
    is_admin = bool(user.get("is_admin"))
    pub = is_public_mode()
    limit = get_ai_daily_limit()
    resp: dict[str, Any] = {
        "is_admin": is_admin,
        "public_mode": pub,
        "has_api_key": engine.has_api_key,
        "profile": get_profile(uid),
        "ai_usage": {"used": get_ai_usage_today(uid), "limit": limit, "unlimited": is_admin},
    }
    # STRICT SECURITY: Only Admin ever sees model/prefetch/key status (and in public mode key value is NEVER revealed)
    if is_admin:
        key = load_api_key()
        if pub:
            masked = "Đã bảo mật trong Cloud Environment Secrets" if key else ""
        else:
            masked = f"{key[:6]}...{key[-4:]}" if len(key) > 12 else ("Đã cấu hình" if key else "")
        resp["api_key_masked"] = masked
        resp["can_edit_api_key"] = not pub
        resp["model"] = load_model_name()
        resp["available_models"] = AVAILABLE_MODELS
        resp["prefetch_enabled"] = get_prefetch_enabled()
        resp["prefetch_target"] = get_prefetch_target()
    return resp


@app.post("/api/settings")
def api_save_settings(payload: SettingsPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    uid = user["id"]
    is_admin = bool(user.get("is_admin"))
    pub = is_public_mode()

    # Non-admin users can NEVER touch API key, model, or server prefetch
    if not is_admin:
        if payload.api_key is not None or payload.model is not None or payload.prefetch_enabled is not None:
            raise HTTPException(status_code=403, detail="Chỉ quản trị viên mới có quyền chỉnh cấu hình AI của máy chủ.")
    else:
        if payload.api_key is not None and payload.api_key.strip():
            if pub:
                raise HTTPException(status_code=403, detail="Ở chế độ Cloud công khai, hãy đổi GEMINI_API_KEY trong phần Secrets của nền tảng Cloud.")
            save_api_key(payload.api_key)
            engine.refresh_config(api_key=payload.api_key)
        if payload.model is not None and payload.model.strip():
            save_model_name(payload.model)
            engine.refresh_config(model=payload.model)
        if payload.prefetch_enabled is not None:
            set_prefetch_settings(enabled=payload.prefetch_enabled)
        bank_worker.wake()

    profile = update_profile_settings(
        name=payload.name,
        exam_type=payload.exam_type,
        target_band=payload.target_band,
        user_id=uid,
    )
    return {
        "ok": True,
        "is_admin": is_admin,
        "has_api_key": engine.has_api_key,
        "profile": profile,
    }


@app.post("/api/roadmap/toggle")
def api_toggle_roadmap(payload: RoadmapTogglePayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    roadmap = toggle_roadmap_task(payload.task_id, payload.done, user_id=user["id"])
    return {"roadmap": roadmap}


@app.get("/api/roadmap/preview/{preset}")
def preview_roadmap(preset: str):
    if preset == "10w":
        return ROADMAP_10W
    if preset == "6w":
        return ROADMAP_55
    raise HTTPException(status_code=404, detail="Không tìm thấy lộ trình")


@app.post("/api/roadmap/preset")
def api_switch_roadmap_preset(payload: RoadmapPresetPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    if payload.preset == "6w":
        rm = ROADMAP_55
        summary = (
            "Lộ trình Cấp tốc 6 tuần (nền ~4.5 → 5.5+): Tập trung vá nhanh các lỗi câu/Collocation, "
            "luyện dày Listening/Reading & Writing/Speaking có bấm giờ mỗi tuần."
        )
    else:
        rm = ROADMAP_10W
        summary = (
            "Lộ trình Chắc nền 10 tuần (từ 3.5–4.0 → IELTS 5.0–5.5+): Học đều ~30 phút/ngày qua 26 bài Ngữ pháp (A1–B2), "
            "340 thẻ từ vựng theo 19 chủ đề, luyện phát âm và tăng dần độ dài bài nghe, đọc."
        )
    profile = set_user_roadmap_preset(rm, summary, user_id=user["id"])
    return {"roadmap": profile.get("roadmap", []), "diagnosis_summary": profile.get("diagnosis_summary", "")}


# ------------------------------------------------------------------ Question Bank API


@app.get("/api/bank")
def api_bank_list(skill: str = "all", limit: int = 300) -> dict[str, Any]:
    return {"items": bank_list(skill=skill, limit=limit), "stats": bank_stats()}


@app.get("/api/practice-exams/{number}")
def get_practice_exam(number: int, user: dict[str, Any] | None = Depends(get_optional_user)):
    if not 1 <= number <= 5:
        raise HTTPException(status_code=404, detail="Không tìm thấy bộ luyện thi")
    paper = exam_paper(number)
    allow_tts = (not is_public_mode()) or (user is not None)
    l_keys = exam_listening_keys(number)
    bank_map = bank_by_seed_keys(l_keys)
    for idx, item in enumerate(paper.get("listening", [])):
        sk = l_keys[idx] if idx < len(l_keys) else ""
        b_item = bank_map.get(sk)
        if b_item:
            deco = _decorate_bank_item(b_item, allow_audio_enqueue=allow_tts)
            item["bank_id"] = deco.get("bank_id")
            item["audio_url"] = deco.get("audio_url")
            item["audio_pending"] = bool(deco.get("audio_pending"))
    return paper


@app.post("/api/practice-exams/{number}/grade")
def grade_practice_exam(number: int, answers: dict[str, str]):
    if not 1 <= number <= 5:
        raise HTTPException(status_code=404, detail="Không tìm thấy bộ luyện thi")
    return mark_exam(number, answers)


@app.post("/api/practice-exams/{number}/save")
def save_practice_exam_result(
    number: int,
    answers: dict[str, str],
    request: Request,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if not 1 <= number <= 5:
        raise HTTPException(status_code=404, detail="Không tìm thấy bộ luyện thi")
    scores = mark_exam(number, answers)
    uid = user["id"]
    submissions = []
    bands: dict[str, float] = {}
    for skill in ("listening", "reading"):
        res = scores[skill]
        answered_count = sum(1 for d in res["details"] if (answers.get(d["key"]) or "").strip())
        if answered_count == 0:
            continue
        band = estimate_objective_band(res["correct"], len(res["details"]) or 40)
        bands[skill] = band
        submissions.append(dict(
            skill=skill,
            subtype=f"Practice Exam {number}",
            title=f"Bộ luyện thi {number} · {skill.title()} ({res['correct']}/40)",
            prompt_data={"exam_number": number, "total_questions": len(res["details"])},
            user_answer=f"{res['correct']}/40 câu đúng ({answered_count} câu đã điền)",
            band_score=band,
            criteria={"correct_count": res["correct"], "total": len(res["details"]), "weak_types": res["errors"]},
            feedback={
                "overall_band": band,
                "correct_count": res["correct"],
                "total": len(res["details"]),
                "summary_vi": f"Bộ {number} ({skill.title()}): đúng {res['correct']}/40 câu (~Band {band:.1f}).",
            },
        ))
    if not submissions:
        raise HTTPException(status_code=400, detail="Bạn cần trả lời ít nhất 1 câu Listening hoặc Reading trước khi lưu kết quả.")
    attempt = request.headers.get("X-Exam-Attempt") or hashlib.sha256(
        json.dumps(answers, sort_keys=True).encode()).hexdigest()
    if len(attempt) > 80:
        raise HTTPException(status_code=400, detail="Mã lượt thi không hợp lệ.")
    return persist_exam_attempt(uid, number, attempt, submissions, bands)


@app.get("/api/bank/{bank_id}")
def api_bank_open(bank_id: int, user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    item = bank_get(bank_id, mark_served=True)
    if not item:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề trong kho.")
    # In public mode, only trigger background TTS generation for logged-in users so bots don't drain TTS quota
    allow_tts = (not is_public_mode()) or (user is not None)
    return _decorate_bank_item(item, allow_audio_enqueue=allow_tts)


@app.get("/api/bank/{bank_id}/audio")
def api_bank_audio_status(bank_id: int) -> dict[str, Any]:
    item = bank_get(bank_id, mark_served=False)
    if not item:
        raise HTTPException(status_code=404, detail="Không tìm thấy đề trong kho.")
    skill = item["skill"]
    payload = item["payload"]
    pending = bank_worker.is_audio_pending(bank_id)
    err = bank_worker.get_audio_error(bank_id)
    ready = payload_has_audio(skill, payload)

    if skill == "placement":
        return {
            "ready": ready,
            "pending": pending,
            "listening_audio_url": (payload.get("listening") or {}).get("audio_url"),
            "speaking_audio_url": (payload.get("speaking") or {}).get("audio_url"),
            "error": err,
        }
    return {"ready": ready, "pending": pending, "audio_url": payload.get("audio_url"), "error": err}


@app.post("/api/bank/prefetch")
def api_bank_prefetch(payload: PrefetchConfigPayload, _admin: dict[str, Any] = Depends(require_admin)) -> dict[str, Any]:
    set_prefetch_settings(enabled=payload.enabled, target=payload.target)
    if payload.wake:
        bank_worker.wake()
    return {"worker": bank_worker.status(), "stats": bank_stats()}


@app.post("/api/bank/generate")
def api_bank_generate_one(
    payload: BankBatchGeneratePayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if is_public_mode() and not user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Chỉ quản trị viên mới có thể thêm đề AI vào kho chung.")
    _check_ai_access(user)
    profile = get_profile(user["id"])
    exam_type = profile.get("exam_type", "Academic")
    target_band = float(profile.get("target_band") or 6.0)
    skill = payload.skill.lower().strip()
    subtype = payload.subtype.strip()

    try:
        if skill == "listening":
            subtype = subtype or "Part 1"
            ex = engine.generate_listening_exercise(part=subtype, target_band=target_band, topic=payload.topic, with_audio=False)
        elif skill == "reading":
            subtype = subtype or exam_type
            ex = engine.generate_reading_exercise(exam_type=subtype, target_band=target_band, topic=payload.topic)
        elif skill == "writing":
            task_type = "Task 1" if "1" in subtype else "Task 2"
            subtype = f"Task 1 {exam_type}" if task_type == "Task 1" else "Task 2"
            ex = engine.generate_writing_prompt(task_type=task_type, exam_type=exam_type, target_band=target_band, topic=payload.topic)
        elif skill == "speaking":
            subtype = subtype or "Part 1"
            ex = engine.generate_speaking_prompt(part=subtype, target_band=target_band, topic=payload.topic, with_audio=False)
        elif skill == "placement":
            subtype = exam_type
            ex = engine.generate_placement_test(exam_type=exam_type, with_audio=False)
        else:
            raise HTTPException(status_code=400, detail=f"Kỹ năng không hợp lệ: {skill}")

        bank_id = bank_add(skill, subtype, ex, source="ai", served=False)
        if skill in ("listening", "speaking", "placement"):
            bank_worker.enqueue_audio(bank_id)
        item = bank_get(bank_id, mark_served=False)
        return {"item": item, "stats": bank_stats()}
    except HTTPException:
        raise
    except Exception as exc:
        _handle_gemini_error(exc)


# ------------------------------------------------------------------ Placement Test


@app.post("/api/placement/generate")
def api_placement_generate(
    payload: PlacementGeneratePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    exam_type = payload.exam_type or (user.get("exam_type") if user else "Academic")

    if payload.mode != "ai":
        item = _pick_from_bank("placement", exam_type, allow_any_subtype=True)
        if item is not None:
            return _decorate_bank_item(item, allow_audio_enqueue=(not is_public_mode()) or (user is not None))

    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để dùng AI tạo đề mới.")
    _check_ai_access(user)
    try:
        ex = engine.generate_placement_test(exam_type=exam_type, with_audio=False)
        bank_id = bank_add("placement", exam_type, ex, source="ai", served=True)
        item = bank_get(bank_id, mark_served=False)
        assert item is not None
        return _decorate_bank_item(item)
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/placement/evaluate")
def api_placement_evaluate(
    payload: PlacementEvaluatePayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    _check_ai_access(user)
    uid = user["id"]
    profile = get_profile(uid)
    try:
        report = engine.evaluate_placement_test(
            test_data=payload.test_data,
            listening_answers=payload.listening_answers,
            reading_answers=payload.reading_answers,
            writing_answer=payload.writing_answer,
            speaking_transcript=payload.speaking_transcript,
            target_band=float(profile.get("target_band", 5.5)),
            exam_type=profile.get("exam_type", "Academic"),
        )
        updated_profile = save_placement_result(
            listening=report["listening_band"],
            reading=report["reading_band"],
            writing=report["writing_band"],
            speaking=report["speaking_band"],
            summary=report["summary_vi"],
            roadmap=report.get("roadmap", []),
            full_report=report,
            user_id=uid,
        )
        for v in report.get("starter_vocab", []):
            add_vocab(
                word=v["word"],
                ipa=v.get("ipa", ""),
                meaning_vi=v.get("meaning_vi", ""),
                example=v.get("example", ""),
                band_level=v.get("band_level", "5.5"),
                source_skill="Placement Test",
                user_id=uid,
            )
        add_xp(50, user_id=uid)
        return {"report": report, "profile": updated_profile}
    except Exception as exc:
        _handle_gemini_error(exc)


# ------------------------------------------------------------------ Listening


@app.post("/api/listening/generate")
def api_listening_generate(
    payload: ListeningGeneratePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    if payload.mode != "ai":
        item = _pick_from_bank("listening", payload.part, topic=payload.topic)
        if item is not None:
            return _decorate_bank_item(item, allow_audio_enqueue=(not is_public_mode()) or (user is not None))

    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để dùng AI tạo đề mới.")
    _check_ai_access(user)
    profile = get_profile(user["id"])
    band = float(profile.get("listening_band") or profile.get("target_band") or 5.5)
    try:
        ex = engine.generate_listening_exercise(part=payload.part, target_band=band, topic=payload.topic, with_audio=False)
        bank_id = bank_add("listening", payload.part, ex, source="ai", served=True)
        item = bank_get(bank_id, mark_served=False)
        assert item is not None
        return _decorate_bank_item(item)
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/listening/grade")
def api_listening_grade(
    payload: ListeningGradePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    result = engine.grade_listening(payload.exercise, payload.answers)
    sub_id = None
    if user is not None:
        sub_id = record_submission(
            skill="listening",
            subtype=payload.exercise.get("part", "Part 1"),
            title=payload.exercise.get("title", "IELTS Listening Practice"),
            prompt_data={"part": payload.exercise.get("part"), "title": payload.exercise.get("title")},
            user_answer=json.dumps(payload.answers, ensure_ascii=False),
            band_score=result["band_score"],
            criteria={"correct": f"{result['correct_count']}/{result['total']}"},
            feedback=result,
            user_id=user["id"],
        )
        add_xp(25, user_id=user["id"])
    return {**result, "submission_id": sub_id, "saved": user is not None}


# ------------------------------------------------------------------ Reading


@app.post("/api/reading/generate")
def api_reading_generate(
    payload: ReadingGeneratePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    exam_type = user.get("exam_type", "Academic") if user else "Academic"

    if payload.mode != "ai" and not payload.custom_passage.strip():
        item = _pick_from_bank("reading", exam_type, topic=payload.topic, allow_any_subtype=True)
        if item is not None:
            return _decorate_bank_item(item, allow_audio_enqueue=False)

    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để dùng AI tạo đề Reading mới.")
    _check_ai_access(user)
    profile = get_profile(user["id"])
    band = float(profile.get("reading_band") or profile.get("target_band") or 5.5)
    try:
        ex = engine.generate_reading_exercise(
            exam_type=exam_type,
            target_band=band,
            topic=payload.topic,
            custom_passage=payload.custom_passage,
        )
        bank_id = bank_add("reading", exam_type, ex, source="ai", served=True)
        item = bank_get(bank_id, mark_served=False)
        assert item is not None
        return _decorate_bank_item(item, allow_audio_enqueue=False)
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/reading/grade")
def api_reading_grade(
    payload: ReadingGradePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    result = engine.grade_reading(payload.exercise, payload.answers)
    sub_id = None
    if user is not None:
        sub_id = record_submission(
            skill="reading",
            subtype=user.get("exam_type", "Academic"),
            title=payload.exercise.get("title", "IELTS Reading Practice"),
            prompt_data={"title": payload.exercise.get("title")},
            user_answer=json.dumps(payload.answers, ensure_ascii=False),
            band_score=result["band_score"],
            criteria={"correct": f"{result['correct_count']}/{result['total']}"},
            feedback=result,
            user_id=user["id"],
        )
        add_xp(25, user_id=user["id"])
    return {**result, "submission_id": sub_id, "saved": user is not None}


# ------------------------------------------------------------------ Writing


@app.post("/api/writing/generate")
def api_writing_generate(
    payload: WritingGeneratePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    exam_type = user.get("exam_type", "Academic") if user else "Academic"
    subtype = f"Task 1 {exam_type}" if payload.task_type == "Task 1" else "Task 2"

    if payload.mode != "ai":
        item = _pick_from_bank("writing", subtype, topic=payload.topic)
        if item is not None:
            return _decorate_bank_item(item, allow_audio_enqueue=False)

    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để dùng AI tạo đề Writing mới.")
    _check_ai_access(user)
    profile = get_profile(user["id"])
    band = float(profile.get("target_band") or 5.5)
    try:
        ex = engine.generate_writing_prompt(
            task_type=payload.task_type,
            exam_type=exam_type,
            target_band=band,
            topic=payload.topic,
        )
        bank_id = bank_add("writing", subtype, ex, source="ai", served=True)
        item = bank_get(bank_id, mark_served=False)
        assert item is not None
        return _decorate_bank_item(item, allow_audio_enqueue=False)
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/writing/grade")
async def api_writing_grade(
    task_type: str = Form("Task 2"),
    title: str = Form("IELTS Writing Practice"),
    prompt_text: str = Form(...),
    essay: str = Form(...),
    chart_image: UploadFile | None = File(None),
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if not essay.strip():
        raise HTTPException(status_code=400, detail="Bạn chưa nhập bài viết để chấm điểm.")
    _check_ai_access(user)

    chart_bytes: bytes | None = None
    chart_mime: str | None = None
    if chart_image is not None and chart_image.filename:
        chart_bytes = await chart_image.read()
        chart_mime = chart_image.content_type or "image/png"

    uid = user["id"]
    profile = get_profile(uid)
    try:
        result = engine.grade_writing(
            task_type=task_type,
            prompt_text=prompt_text,
            essay=essay,
            target_band=float(profile.get("target_band") or 5.5),
            chart_bytes=chart_bytes,
            chart_mime=chart_mime,
        )
        sub_id = record_submission(
            skill="writing",
            subtype=task_type,
            title=title or f"IELTS Writing {task_type}",
            prompt_data={"task_type": task_type, "prompt": prompt_text},
            user_answer=essay,
            band_score=result["overall_band"],
            criteria=result["criteria"],
            feedback=result,
            user_id=uid,
        )
        add_xp(35, user_id=uid)
        return {**result, "submission_id": sub_id}
    except Exception as exc:
        _handle_gemini_error(exc)


# ------------------------------------------------------------------ Speaking & Audio


@app.post("/api/speaking/generate")
def api_speaking_generate(
    payload: SpeakingGeneratePayload,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    if payload.mode != "ai":
        item = _pick_from_bank("speaking", payload.part, topic=payload.topic)
        if item is not None:
            return _decorate_bank_item(item, allow_audio_enqueue=(not is_public_mode()) or (user is not None))

    if user is None:
        raise HTTPException(status_code=401, detail="Vui lòng đăng nhập để dùng AI tạo đề Speaking mới.")
    _check_ai_access(user)
    profile = get_profile(user["id"])
    band = float(profile.get("target_band") or 5.5)
    try:
        ex = engine.generate_speaking_prompt(part=payload.part, target_band=band, topic=payload.topic, with_audio=False)
        bank_id = bank_add("speaking", payload.part, ex, source="ai", served=True)
        item = bank_get(bank_id, mark_served=False)
        assert item is not None
        return _decorate_bank_item(item)
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/transcribe")
async def api_transcribe(
    audio: UploadFile = File(...),
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    raw = await audio.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Không nhận được dữ liệu âm thanh từ microphone.")
    _check_ai_access(user)
    suffix = Path(audio.filename or "").suffix.lower()
    if not suffix or suffix not in (".webm", ".m4a", ".mp4", ".ogg", ".wav", ".mp3"):
        ctype = (audio.content_type or "").lower()
        if "mp4" in ctype or "m4a" in ctype or "aac" in ctype:
            suffix = ".m4a"
        elif "ogg" in ctype:
            suffix = ".ogg"
        elif "wav" in ctype:
            suffix = ".wav"
        else:
            suffix = ".webm"
    try:
        transcript = engine.transcribe_audio_bytes(raw, suffix=suffix)
        return {"transcript": transcript}
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/speaking/grade")
def api_speaking_grade(
    payload: SpeakingGradePayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if not payload.transcript.strip():
        raise HTTPException(status_code=400, detail="Chưa có nội dung câu trả lời Speaking để chấm điểm.")
    _check_ai_access(user)
    uid = user["id"]
    profile = get_profile(uid)
    try:
        result = engine.grade_speaking(
            part=payload.part,
            prompt_summary=payload.prompt_summary,
            transcript=payload.transcript,
            target_band=float(profile.get("target_band") or 5.5),
        )
        sub_id = record_submission(
            skill="speaking",
            subtype=payload.part,
            title=f"{payload.part}: {payload.topic or 'IELTS Speaking'}",
            prompt_data={"part": payload.part, "prompt": payload.prompt_summary},
            user_answer=payload.transcript,
            band_score=result["overall_band"],
            criteria=result["criteria"],
            feedback=result,
            user_id=uid,
        )
        add_xp(35, user_id=uid)
        return {**result, "submission_id": sub_id}
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/speaking/grade-audio")
async def api_speaking_grade_audio(
    part: str = Form("Part 1"),
    topic: str = Form(""),
    prompt_summary: str = Form(...),
    transcript: str = Form(""),
    audio: UploadFile | None = File(None),
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    audio_bytes: bytes | None = None
    audio_mime: str | None = None
    if audio is not None and audio.filename:
        raw = await audio.read()
        if raw and len(raw) > 100:
            audio_bytes = raw
            audio_mime = audio.content_type or "audio/webm"
    if not transcript.strip() and not audio_bytes:
        raise HTTPException(status_code=400, detail="Chưa có bản ghi âm hoặc nội dung câu trả lời Speaking để chấm điểm.")
    _check_ai_access(user)
    uid = user["id"]
    profile = get_profile(uid)
    try:
        result = engine.grade_speaking(
            part=part,
            prompt_summary=prompt_summary,
            transcript=transcript or "(Xem trực tiếp từ bản ghi âm đính kèm)",
            target_band=float(profile.get("target_band") or 5.5),
            audio_bytes=audio_bytes,
            audio_mime=audio_mime,
        )
        sub_id = record_submission(
            skill="speaking",
            subtype=part,
            title=f"{part}: {topic or 'IELTS Speaking'}",
            prompt_data={"part": part, "prompt": prompt_summary, "graded_from_audio": result.get("graded_from_audio", False)},
            user_answer=transcript or "(Audio recording)",
            band_score=result["overall_band"],
            criteria=result["criteria"],
            feedback=result,
            user_id=uid,
        )
        add_xp(35, user_id=uid)
        return {**result, "submission_id": sub_id}
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/tts")
def api_tts(payload: TtsPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    _check_ai_access(user)
    try:
        url = engine.synthesize_single_speaker(payload.text, voice=payload.voice, style=payload.style)
        return {"audio_url": url}
    except Exception as exc:
        _handle_gemini_error(exc)


# ------------------------------------------------------------------ 1-on-1 Tutor Chat


@app.post("/api/tutor/chat")
def api_tutor_chat(payload: TutorChatPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    if not payload.message.strip():
        raise HTTPException(status_code=400, detail="Vui lòng nhập câu hỏi.")
    _check_ai_access(user)
    uid = user["id"]
    profile = get_profile(uid)
    try:
        reply = engine.chat_tutor(payload.message, profile=profile, reset=payload.reset, user_id=uid)
        return {"reply": reply}
    except Exception as exc:
        _handle_gemini_error(exc)


# ------------------------------------------------------------------ Personal Vocabulary & History


@app.get("/api/vocab")
def api_list_vocab(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    if user is None:
        return {"items": [], "authenticated": False}
    return {"items": list_rich_vocab(user_id=user["id"]), "authenticated": True}


@app.post("/api/vocab")
def api_add_vocab(payload: VocabAddPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    if not payload.word.strip():
        raise HTTPException(status_code=400, detail="Từ vựng không được để trống.")
    item = add_rich_vocab(
        word=payload.word,
        ipa=payload.ipa,
        meaning_vi=payload.meaning_vi,
        example=payload.example,
        band_level=payload.band_level,
        source_skill=payload.source_skill,
        pos_vi=payload.pos_vi,
        usage_vi=payload.usage_vi,
        examples=payload.examples,
        user_id=user["id"],
    )
    return {"item": item}


@app.post("/api/vocab/bulk")
def api_bulk_add_vocab(payload: VocabBulkPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    uid = user["id"]
    added = 0
    for line in (payload.raw_text or "").splitlines():
        raw = line.strip()
        if not raw:
            continue
        sep = "\t" if "\t" in raw else ("|" if "|" in raw else (" - " if " - " in raw else None))
        if sep:
            parts = [p.strip() for p in raw.split(sep)]
            word = parts[0]
            meaning = parts[1] if len(parts) > 1 else ""
            example = parts[2] if len(parts) > 2 else ""
        else:
            word, meaning, example = raw, "", ""
        if word:
            add_rich_vocab(
                word=word,
                meaning_vi=meaning,
                example=example,
                source_skill="Tự nhập",
                examples=[{"en": example, "cloze": example.replace(word, "•••"), "vi": meaning}] if example else [],
                user_id=uid,
            )
            added += 1
    if added > 0:
        add_xp(10, user_id=uid)
    return {"added": added, "items": list_rich_vocab(user_id=uid)}


@app.post("/api/vocab/{vocab_id}/review")
def api_review_vocab_srs(
    vocab_id: int,
    payload: VocabReviewPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    item = review_vocab_srs(vocab_id, payload.remembered, user_id=user["id"])
    if not item:
        raise HTTPException(status_code=404, detail="Không tìm thấy từ vựng.")
    return {"ok": True, "item": item, "growth": get_growth_status(user["id"])}


@app.patch("/api/vocab/{vocab_id}")
def api_toggle_vocab(
    vocab_id: int,
    payload: VocabMasteredPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    ok = toggle_vocab_mastered(vocab_id, payload.mastered, user_id=user["id"])
    if not ok:
        raise HTTPException(status_code=404, detail="Không tìm thấy từ vựng.")
    return {"ok": True}


@app.delete("/api/vocab/{vocab_id}")
def api_delete_vocab(vocab_id: int, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    ok = delete_vocab(vocab_id, user_id=user["id"])
    if not ok:
        raise HTTPException(status_code=404, detail="Không tìm thấy từ vựng.")
    return {"ok": True}


@app.get("/api/history")
def api_history(
    skill: str = "all",
    limit: int = 40,
    user: dict[str, Any] | None = Depends(get_optional_user),
) -> dict[str, Any]:
    if user is None:
        return {"items": [], "authenticated": False}
    return {"items": get_submissions(skill=skill, limit=limit, user_id=user["id"]), "authenticated": True}


@app.get("/api/history/{sub_id}")
def api_history_detail(sub_id: int, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    item = get_submission_by_id(sub_id, user_id=user["id"])
    if not item:
        raise HTTPException(status_code=404, detail="Không tìm thấy bài làm.")
    return {"item": item}


# ------------------------------------------------------------------ Foundation, Curriculum & Personal Notes


@app.get("/api/foundation")
def api_foundation_data(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    return {
        "grammar_lessons": GRAMMAR_LESSONS,
        "error_fix": ERROR_FIX_EXERCISES,
        "collocations": COLLOCATION_EXERCISES,
        "translate": TRANSLATE_EXERCISES,
        "dictation": DICTATION_EXERCISES,
        "done_ids": get_foundation_done(user["id"]) if user else [],
    }


@app.post("/api/foundation/complete")
def api_foundation_complete(
    payload: FoundationCompletePayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    done_ids = mark_foundation_done(payload.item_id, payload.done, user_id=user["id"])
    return {"done_ids": done_ids}


@app.post("/api/foundation/check-translate")
def api_foundation_check_translate(
    payload: TranslateCheckPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if not payload.user_en.strip():
        raise HTTPException(status_code=400, detail="Bạn chưa nhập câu dịch tiếng Anh.")
    _check_ai_access(user)
    uid = user["id"]
    try:
        res = engine.check_translation(payload.vi_text, payload.user_en, payload.sample_en)
        done_ids = get_foundation_done(uid)
        if payload.item_id and res.get("is_good"):
            done_ids = mark_foundation_done(payload.item_id, True, user_id=uid)
            add_xp(15, user_id=uid)
        return {**res, "done_ids": done_ids}
    except Exception as exc:
        _handle_gemini_error(exc)


@app.get("/api/curriculum")
def api_curriculum(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    if user is None:
        return {
            "authenticated": False,
            "grammar_lessons": GRAMMAR_LESSONS,
            "vocab_topics": VOCAB_TOPICS,
            "pronunciation_lessons": PRONUNCIATION_LESSONS,
            "part1_drills": PART1_DRILLS,
            "microskills_lessons": MICROSKILLS_LESSONS,
            "error_fix": ERROR_FIX_EXERCISES,
            "collocations": COLLOCATION_EXERCISES,
            "translate": TRANSLATE_EXERCISES,
            "dictation": DICTATION_EXERCISES,
            "lesson_stars": {},
            "card_memory": {},
            "grammar_checklists": {},
            "done_ids": [],
            "growth": {"xp": 0, "current": GROWTH_STAGES[0], "next": GROWTH_STAGES[1], "percent": 0, "stages": GROWTH_STAGES},
        }
    uid = user["id"]
    return {
        "authenticated": True,
        "grammar_lessons": GRAMMAR_LESSONS,
        "vocab_topics": VOCAB_TOPICS,
        "pronunciation_lessons": PRONUNCIATION_LESSONS,
        "part1_drills": PART1_DRILLS,
        "microskills_lessons": MICROSKILLS_LESSONS,
        "error_fix": ERROR_FIX_EXERCISES,
        "collocations": COLLOCATION_EXERCISES,
        "translate": TRANSLATE_EXERCISES,
        "dictation": DICTATION_EXERCISES,
        "lesson_stars": get_lesson_stars(uid),
        "card_memory": get_card_memory(uid),
        "grammar_checklists": get_grammar_checklists(uid),
        "done_ids": get_foundation_done(uid),
        "growth": get_growth_status(uid),
    }


@app.post("/api/curriculum/checklist")
def api_toggle_grammar_checklist(
    payload: GrammarChecklistPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    checklists = toggle_grammar_checklist(payload.lesson_id, payload.index, payload.checked, user_id=user["id"])
    return {"grammar_checklists": checklists}


@app.post("/api/grammar/check-production")
def api_grammar_check_production(
    payload: ProductionCheckPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    if not payload.user_answer.strip():
        raise HTTPException(status_code=400, detail="Bạn chưa nhập câu trả lời tiếng Anh.")
    _check_ai_access(user)
    uid = user["id"]
    try:
        res = engine.check_production_drill(
            task_prompt_vi=payload.prompt_vi,
            source_en=payload.source_en,
            user_answer=payload.user_answer,
            sample_en=payload.sample_en,
            focus_vi=payload.focus_vi,
        )
        done_ids = get_foundation_done(uid)
        if payload.item_id and res.get("is_good"):
            done_ids = mark_foundation_done(payload.item_id, True, user_id=uid)
            add_xp(15, user_id=uid)
        return {**res, "done_ids": done_ids, "growth": get_growth_status(uid)}
    except Exception as exc:
        _handle_gemini_error(exc)


@app.post("/api/curriculum/stars")
def api_set_lesson_stars(
    payload: LessonProgressPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    uid = user["id"]
    stars = set_lesson_stars(payload.lesson_id, payload.stars, user_id=uid)
    return {"lesson_stars": stars, "growth": get_growth_status(uid)}


@app.post("/api/curriculum/card-memory")
def api_set_card_memory(
    payload: CardMemoryPayload,
    user: dict[str, Any] = Depends(require_user),
) -> dict[str, Any]:
    uid = user["id"]
    mem = set_card_memory(payload.card_id, payload.status, user_id=uid)
    return {"card_memory": mem, "growth": get_growth_status(uid)}


@app.get("/api/notes")
def api_get_notes(user: dict[str, Any] | None = Depends(get_optional_user)) -> dict[str, Any]:
    if user is None:
        return {"notes": "", "authenticated": False}
    return {"notes": get_study_notes(user["id"]), "authenticated": True}


@app.post("/api/notes")
def api_save_notes(payload: StudyNotesPayload, user: dict[str, Any] = Depends(require_user)) -> dict[str, Any]:
    saved = save_study_notes(payload.notes, user_id=user["id"])
    return {"notes": saved}


# Classroom progression is independent of the optional weekly practice schedule.
from app import class_course as course


@app.get("/api/classes")
def class_overview(user=Depends(get_optional_user)):
    if user:
        with course.progress(user["id"]) as state:
            return {"classes": course.catalog(), "state": state}
    return {"classes": course.catalog(), "state": course.fresh()}


@app.post("/api/classes/{level}/lessons/{lesson}")
def class_mark_lesson(level: int, lesson: int, user=Depends(require_user)):
    with course.progress(user["id"]) as state:
        if not 1 <= level <= 4 or level != state["level"] or state["complete"]:
            raise HTTPException(409, "Lớp này chưa mở hoặc đã hoàn thành.")
        if not 0 <= lesson < len(course.LEVELS[level-1][3]):
            raise HTTPException(404,"Không tìm thấy bài học.")
        if lesson not in state["lessons"]:
            state["lessons"].append(lesson)
        return state


@app.get("/api/classes/{level}/test/{skill}")
def class_test(level: int, skill: str, user=Depends(require_user)):
    with course.progress(user["id"]) as state:
        version=state["tries"].get(skill,0)
        course.check(state,level,skill,version)
    ex=course.exercise(user["id"],level,skill,version)
    for question in ex.get("questions",[]):
        question.pop("answer")
    if skill=="listening":
        ex.pop("source",None)
        ex["audio_url"]=f"/static/class-audio/l{level}-{version%2 if level else 0}.wav"
    return {**ex,"version":version}


@app.post("/api/classes/{level}/test/{skill}")
def class_grade(level: int, skill: str, version: int=Form(...), answer: str=Form(""),
                skip: bool=Form(False), audio: UploadFile | None=File(None), user=Depends(require_user)):
    uid=user["id"]
    with course.progress(uid) as state:
        course.check(state,level,skill,version)
    ex=course.exercise(uid,level,skill,version)
    if skip and not level:
        result={"score":0,"tip":"Hãy bắt đầu với bài hướng dẫn của kỹ năng này."}
    elif skill in ("reading","listening"):
        try:
            choices=json.loads(answer)
        except ValueError:
            choices=None
        qs=ex["questions"]
        if not isinstance(choices,list) or len(choices)!=len(qs) or any(not isinstance(v,str) or len(v)>200 or not v.strip() or (q["options"] and v not in q["options"]) for v,q in zip(choices,qs)):
            raise HTTPException(400,"Chọn một đáp án cho từng câu.")
        from app.gemini_ielts import matches_answer
        correct=sum(matches_answer(v,q["answer"]) for v,q in zip(choices,qs))
        result={"score":round(100*correct/len(qs)), "tip":f"Đúng {correct}/{len(qs)} câu."}
    else:
        mime=""
        if skill=="speaking":
            mime=(audio.content_type or "").split(";")[0].strip().lower() if audio else ""
            mime={"audio/mp4":"audio/m4a","audio/x-m4a":"audio/m4a","audio/x-wav":"audio/wav","audio/mpeg":"audio/mp3","video/webm":"audio/webm"}.get(mime,mime)
            if mime in ("","application/octet-stream") and audio and audio.filename:
                ext=audio.filename.rsplit(".",1)[-1].lower() if "." in audio.filename else ""
                mime={"weba":"audio/webm","webm":"audio/webm","wav":"audio/wav","ogg":"audio/ogg","mp3":"audio/mp3","m4a":"audio/m4a"}.get(ext,mime)
            if mime not in ("audio/m4a","audio/webm","audio/wav","audio/ogg","audio/mp3"):
                raise HTTPException(400,"Chọn bản ghi âm WAV, WebM, OGG, MP3 hoặc M4A.")
            response=audio.file.read(8*1024*1024+1)
            if not 100<len(response)<=8*1024*1024:
                raise HTTPException(400,"Chọn bản ghi có âm thanh, tối đa 8 MB.")
        else:
            response=answer.strip()
            if not 1<=len(response)<=4000:
                raise HTTPException(400,"Nhập bài viết tối đa 4.000 ký tự.")
        _check_ai_access(user)
        try:
            result=course.evaluate_product(engine,level,skill,ex["prompt"],response,mime)
        except Exception as exc:
            _handle_gemini_error(exc)
    with course.progress(uid) as state:
        course.check(state,level,skill,version)
        course.apply_score(state,skill,result)
        if state["level"]!=level or state["complete"] or len(state["scores"])==4:
            import uuid
            state["pending_result"]=uuid.uuid4().hex
        return state

@app.get("/api/classes/{level}/practice")
def class_practice(level: int, user=Depends(require_user)):
    with course.progress(user["id"]) as state:
        if not 1 <= level <= state["level"]:
            raise HTTPException(409, "Bài học của lớp này chưa mở.")
    return course.PRACTICE[level-1]

@app.post("/api/classes/result/{receipt}/open")
def open_class_result(receipt: str, user=Depends(require_user)):
    with course.progress(user["id"]) as state:
        if state.get("pending_result")==receipt:
            del state["pending_result"]
        return state


@app.post("/api/classes/reset")
def reset_class_progress(user=Depends(require_user)):
    with course.progress(user["id"]) as state:
        state.clear()
        state.update(course.fresh())
        return state
