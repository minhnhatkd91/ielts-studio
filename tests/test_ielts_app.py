"""End-to-end verification tests for IELTS AI Studio."""

from __future__ import annotations

import pathlib
import py_compile
import subprocess
import sys
import tempfile
import time
import urllib.request
import json

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    from google.genai._gaos.types import interactions as itypes
    import app.database as db
    from app.gemini_ielts import IeltsGeminiEngine

    # 1. Compile all Python files
    for pyf in ROOT.rglob("*.py"):
        if ".venv" not in pyf.parts:
            py_compile.compile(str(pyf), doraise=True)
    print("1. All Python modules compiled cleanly.")

    # 2. Validate structured JSON Interactions API schema
    json_req = itypes.CreateModelInteraction.model_validate(
        {
            "model": "gemini-4-hydrogen",
            "input": "Grade this essay",
            "system_instruction": "IELTS Examiner",
            "response_format": {
                "type": "text",
                "mime_type": "application/json",
                "schema": {
                    "type": "object",
                    "properties": {"overall_band": {"type": "number"}},
                    "required": ["overall_band"],
                },
            },
        }
    )
    assert json_req.model == "gemini-4-hydrogen"
    print("2. Structured JSON response_format schema validated.")

    # 3. Validate multi-speaker & single-speaker Gemini 3.8 TTS schemas
    multi_tts = itypes.CreateModelInteraction.model_validate(
        {
            "model": "gemini-3.8-flash-tts",
            "input": [
                {
                    "type": "user_input",
                    "content": [
                        {
                            "type": "text",
                            "text": "Good morning, I would like to book a study room.",
                            "annotations": [
                                {"type": "speech_metadata", "speaker": "Student", "style": "natural"}
                            ],
                        },
                        {
                            "type": "text",
                            "text": "Certainly! Which day were you thinking of?",
                            "annotations": [
                                {"type": "speech_metadata", "speaker": "Librarian", "style": "friendly"}
                            ],
                        },
                    ],
                }
            ],
            "response_format": {"type": "audio"},
            "generation_config": {
                "speech_config": {
                    "speakers": [
                        {"speaker": "Student", "voice": "Kore"},
                        {"speaker": "Librarian", "voice": "Puck"},
                    ]
                }
            },
        }
    )
    assert multi_tts.model == "gemini-3.8-flash-tts"
    print("3. Multi-speaker Gemini 3.8 TTS schema validated.")

    # 4. Validate SQLite database progress, placement, roadmap & vocab on temp DB
    with tempfile.TemporaryDirectory() as tmpdir:
        old_db = db.DB_PATH
        try:
            db.DB_PATH = pathlib.Path(tmpdir) / "test_ielts.db"
            db.init_db()
            prof = db.save_placement_result(
                listening=6.0,
                reading=6.5,
                writing=5.5,
                speaking=6.0,
                summary="Nền tảng khá tốt, cần cải thiện Writing Task 2.",
                roadmap=[{"week": "Tuần 1", "focus": "Writing & Listening", "tasks": ["Luyện 2 bài Part 1"]}],
                full_report={"overall_band": 6.0},
            )
            assert prof["overall_band"] == 6.0
            assert prof["placement_completed"] is True
            assert len(prof["roadmap"]) == 1

            task_id = prof["roadmap"][0]["tasks"][0]["id"]
            rm = db.toggle_roadmap_task(task_id, True)
            assert rm[0]["tasks"][0]["done"] is True

            sub_id = db.record_submission(
                skill="writing",
                subtype="Task 2",
                title="Education Essay",
                prompt_data={"prompt": "Discuss..."},
                user_answer="Sample essay",
                band_score=6.5,
                criteria={"task_response": 6.5},
                feedback={"overall_band": 6.5},
            )
            assert sub_id > 0

            v = db.add_vocab("mitigate", "/ˈmɪt.ɪ.ɡeɪt/", "giảm thiểu", "Policies to mitigate risk.", "7.5+", "Writing")
            assert v["word"] == "mitigate"
            assert db.toggle_vocab_mastered(v["id"], True) is True

            dash = db.get_dashboard_data()
            assert dash["stats"]["total_exercises"] == 2
            assert dash["stats"]["vocab_total"] == 1
            assert len(dash["progress_series"]) == 2
        finally:
            db.DB_PATH = old_db
    print("4. SQLite persistence (placement, roadmap, grading, vocab, dashboard) OK.")

    # 5. Validate objective Listening & Reading grading logic
    eng = IeltsGeminiEngine()
    ls_res = eng.grade_listening(
        {
            "questions": [
                {"id": "1", "question": "Time?", "correct_answer": "9:30", "paraphrase_note_vi": "Note"},
                {"id": "2", "question": "Day?", "correct_answer": "Tuesday", "paraphrase_note_vi": "Note"},
            ],
            "key_vocab": [],
        },
        {"1": "9:30", "2": "tuesday"},
    )
    assert ls_res["correct_count"] == 2 and ls_res["band_score"] == 8.5
    print("5. Objective grading engine OK.")

    # 6. Probe FastAPI routes directly via ASGI (works reliably in any environment)
    import asyncio
    from app.server import app as asgi_app

    async def asgi_get(path: str) -> tuple[int, bytes]:
        status_code = 0
        chunks: list[bytes] = []
        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "GET",
            "scheme": "http",
            "path": path,
            "raw_path": path.encode("ascii"),
            "query_string": b"",
            "headers": [(b"host", b"127.0.0.1:8765")],
            "client": ("127.0.0.1", 12345),
            "server": ("127.0.0.1", 8765),
        }

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        async def send(message):
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
            elif message["type"] == "http.response.body":
                chunks.append(message.get("body", b""))

        await asgi_app(scope, receive, send)
        return status_code, b"".join(chunks)

    async def probe_all() -> None:
        for path in ("/", "/static/styles.css", "/static/app.js", "/api/health", "/api/dashboard", "/api/settings", "/api/vocab", "/api/history"):
            code, body = await asgi_get(path)
            assert code == 200, f"GET {path} returned {code}"
            assert len(body) > 10, f"GET {path} returned empty body"
            if path == "/api/dashboard":
                parsed = json.loads(body.decode("utf-8"))
                assert "profile" in parsed and "progress_series" in parsed

    asyncio.run(probe_all())
    print("6. All 8 FastAPI web & API routes verified 200 OK via ASGI!")


if __name__ == "__main__":
    main()
