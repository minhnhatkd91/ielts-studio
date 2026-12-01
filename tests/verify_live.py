"""Live verification of IELTS AI Studio v2 (Question Bank + Live AI + Background TTS)."""

from __future__ import annotations

import time
import requests


def main() -> None:
    base = "http://127.0.0.1"
    for p in ["/", "/static/styles.css?v=2", "/static/app.js?v=2", "/api/health", "/api/dashboard", "/api/bank"]:
        r = requests.get(base + p, timeout=5)
        assert r.status_code == 200, (p, r.status_code)
    print("1. GET routes OK | health:", requests.get(base + "/api/health", timeout=5).json())

    pl_id = None
    for path, body in [
        ("/api/placement/generate", {"mode": "bank"}),
        ("/api/listening/generate", {"part": "Part 1", "mode": "bank"}),
        ("/api/reading/generate", {"mode": "bank"}),
        ("/api/writing/generate", {"task_type": "Task 2", "mode": "bank"}),
        ("/api/speaking/generate", {"part": "Part 1", "mode": "bank"}),
    ]:
        t0 = time.time()
        r = requests.post(base + path, json=body, timeout=5)
        dt = (time.time() - t0) * 1000
        assert r.status_code == 200, (path, r.status_code, r.text[:200])
        d = r.json()
        bid = d.get("bank_id")
        ap = d.get("audio_pending")
        print(f"2. INSTANT {path}: 200 OK in {dt:.0f}ms | bank_id={bid} | audio_pending={ap}")
        if path == "/api/placement/generate":
            pl_id = bid

    t0 = time.time()
    r = requests.post(
        base + "/api/bank/generate",
        json={"skill": "writing", "subtype": "Task 2", "topic": "Remote work"},
        timeout=35,
    )
    assert r.status_code == 200, (r.status_code, r.text[:300])
    print(f"3. LIVE AI /api/bank/generate: 200 OK in {time.time() - t0:.1f}s | title:", r.json()["item"]["title"])

    time.sleep(6)
    au = requests.get(f"{base}/api/bank/{pl_id}/audio", timeout=5).json()
    print("4. PLACEMENT BACKGROUND AUDIO after 6s:", au)


if __name__ == "__main__":
    main()
