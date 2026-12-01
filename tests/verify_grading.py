"""Verify live audio playback, Placement grading, Writing grading, Speaking grading, and Tutor chat."""

from __future__ import annotations

import sys
import time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.gemini_ielts import IeltsGeminiEngine  # noqa: E402
from app.seed_bank import SEED_ITEMS  # noqa: E402


def main() -> None:
    base = "http://127.0.0.1"
    eng = IeltsGeminiEngine()

    # 1. Verify playable WAV files over HTTP
    bank_items = requests.get(base + "/api/bank?skill=placement", timeout=5).json()["items"]
    pl_id = bank_items[0]["id"]
    au = requests.get(f"{base}/api/bank/{pl_id}/audio", timeout=5).json()
    for label, url in [
        ("Placement Listening WAV", au.get("listening_audio_url")),
        ("Placement Speaking WAV", au.get("speaking_audio_url")),
    ]:
        assert url, f"Missing {label}"
        r = requests.get(base + url, timeout=5)
        assert r.status_code == 200 and r.content[:4] == b"RIFF" and len(r.content) > 20000
        print(f"[OK] {label}: {len(r.content):,} bytes valid RIFF WAV", flush=True)

    # 2. Live Placement Test evaluation (does NOT write to DB)
    pl_data = [x["payload"] for x in SEED_ITEMS if x["skill"] == "placement"][0]
    t0 = time.time()
    rep = eng.evaluate_placement_test(
        test_data=pl_data,
        listening_answers={"1": "B. Oak Hall", "2": "C. £165", "3": "C. Six", "4": "C. The 30th of June"},
        reading_answers={
            "1": "TRUE",
            "2": "FALSE",
            "3": "B. about four years later",
            "4": "B. Adults can still benefit from learning a language",
        },
        writing_answer=(
            "I agree that unpaid community work helps young people develop empathy and teamwork. "
            "For example, volunteering at local shelters teaches practical skills while helping society."
        ),
        speaking_transcript=(
            "In my free time I usually read books and play badminton with friends because it helps me relax after work."
        ),
        target_band=7.0,
        exam_type="Academic",
    )
    overall = rep["overall_band"]
    weeks = len(rep["roadmap"])
    assert overall >= 4.0 and weeks >= 4
    print(f"[OK] Placement Evaluate ({time.time() - t0:.1f}s): Overall={overall} | Roadmap={weeks} weeks", flush=True)

    # 3. Live Writing grading
    t0 = time.time()
    w_res = eng.grade_writing(
        task_type="Task 2",
        prompt_text="Some people believe university education should be free. Do you agree or disagree?",
        essay=(
            "I partly agree that university education should be free because talented students from "
            "low-income families deserve equal opportunities. However, governments face budget limits."
        ),
        target_band=7.0,
    )
    w_band = w_res["overall_band"]
    w_corr = len(w_res["corrections"])
    assert w_band >= 3.5 and w_res["upgraded_essay"]
    print(f"[OK] Writing Grade ({time.time() - t0:.1f}s): Band={w_band} | Corrections={w_corr}", flush=True)

    # 4. Live Speaking grading + Band 8.0 sample audio
    t0 = time.time()
    s_res = eng.grade_speaking(
        part="Part 1",
        prompt_summary="Where is your hometown? What do you like most about it?",
        transcript="My hometown is Da Nang, a coastal city in central Vietnam. I love the beaches and friendly people.",
        target_band=7.0,
    )
    s_band = s_res["overall_band"]
    has_aud = bool(s_res.get("upgraded_audio_url"))
    assert s_band >= 3.5 and s_res["upgraded_answer"]
    print(f"[OK] Speaking Grade ({time.time() - t0:.1f}s): Band={s_band} | Sample audio={has_aud}", flush=True)

    # 5. Live 1-on-1 Tutor Chat
    t0 = time.time()
    reply = eng.chat_tutor(
        "Nói ngắn gọn 1 câu cách nâng điểm Lexical Resource?",
        {"name": "Học viên", "target_band": 7.0, "exam_type": "Academic"},
        reset=True,
    )
    assert len(reply) > 10
    print(f"[OK] Tutor Chat ({time.time() - t0:.1f}s): {reply[:120].replace(chr(10), ' ')}", flush=True)


if __name__ == "__main__":
    main()
