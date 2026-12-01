"""Configuration and environment helpers for IELTS AI Studio (Local & Cloud Multi-User)."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv, set_key

APP_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = APP_DIR / ".env"
SIBLING_ENV_PATH = APP_DIR.parent / "gemini-desktop-assistant" / ".env"

# Load local .env without overriding explicit Cloud/container environment variables
if ENV_PATH.exists():
    load_dotenv(ENV_PATH, override=False)

DATA_DIR = Path(os.environ.get("DATA_DIR", str(APP_DIR / "data"))).resolve()
AUDIO_DIR = DATA_DIR / "audio"
DB_PATH = DATA_DIR / "ielts_tutor.db"

DATA_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

DEFAULT_MODEL = "gemini-3.5-flash-lite"

AVAILABLE_MODELS: list[dict[str, str]] = [
    {"id": "gemini-3.5-flash-lite", "label": "Gemini 3.5 Flash-Lite (Khuyên dùng Free Tier — Rất nhanh)"},
    {"id": "gemini-3.1-flash-lite", "label": "Gemini 3.1 Flash-Lite (Siêu nhẹ, hạn mức cao)"},
    {"id": "gemini-4-hydrogen", "label": "Gemini 4 Hydrogen (Đa năng — Free Tier giới hạn 20 lượt/ngày)"},
    {"id": "gemini-4-argon", "label": "Gemini 4 Argon (Suy luận nhanh)"},
    {"id": "gemini-4-neon", "label": "Gemini 4 Neon (Chấm bài sâu & Thông minh cao)"},
    {"id": "gemini-4-carbon", "label": "Gemini 4 Carbon (Chấm bài chuyên sâu nhất)"},
]


def is_public_mode() -> bool:
    """True when deployed publicly on Cloud (multi-user login required for saving & AI)."""
    return os.environ.get("PUBLIC_MODE", "0").strip().lower() in ("1", "true", "yes", "on")


def get_admin_username() -> str:
    return (os.environ.get("ADMIN_USERNAME", "admin").strip().lower() or "admin")


def get_admin_password() -> str:
    return os.environ.get("ADMIN_PASSWORD", "").strip()


def get_ai_daily_limit() -> int:
    """Max AI evaluations/chats per non-admin user per day in public mode."""
    try:
        return max(1, int(os.environ.get("AI_DAILY_LIMIT", "15")))
    except ValueError:
        return 15


def get_session_secret_env() -> str:
    return os.environ.get("SESSION_SECRET", "").strip()


def get_database_url() -> str:
    """Optional external PostgreSQL URL (Neon / Supabase / Render Postgres) for persistent Cloud storage."""
    raw = os.environ.get("DATABASE_URL", "").strip()
    if raw.startswith("postgres://"):
        return "postgresql://" + raw[len("postgres://") :]
    return raw


def load_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    if ENV_PATH.exists():
        load_dotenv(ENV_PATH, override=False)
        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if key:
            return key
    if not is_public_mode() and SIBLING_ENV_PATH.exists():
        load_dotenv(SIBLING_ENV_PATH, override=False)
        key = os.environ.get("GEMINI_API_KEY", "").strip()
    return key


def save_api_key(api_key: str) -> None:
    cleaned = api_key.strip()
    os.environ["GEMINI_API_KEY"] = cleaned
    if not is_public_mode():
        if not ENV_PATH.exists():
            ENV_PATH.write_text("", encoding="utf-8")
        set_key(str(ENV_PATH), "GEMINI_API_KEY", cleaned)


def load_model_name() -> str:
    if ENV_PATH.exists():
        load_dotenv(ENV_PATH, override=False)
    return os.environ.get("GEMINI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL


def save_model_name(model_name: str) -> None:
    cleaned = model_name.strip() or DEFAULT_MODEL
    os.environ["GEMINI_MODEL"] = cleaned
    if not is_public_mode():
        if not ENV_PATH.exists():
            ENV_PATH.write_text("", encoding="utf-8")
        set_key(str(ENV_PATH), "GEMINI_MODEL", cleaned)


def round_ielts_band(score: float) -> float:
    """Round a raw average to official IELTS 0.5 increments."""
    clamped = max(1.0, min(9.0, float(score)))
    return round(clamped * 2.0) / 2.0
