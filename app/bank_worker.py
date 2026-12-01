"""Background audio generator and AI exercise prefetcher for the IELTS Question Bank."""

from __future__ import annotations

import queue
import threading
import time
from typing import Any

from app.database import (
    bank_add,
    bank_count_unserved,
    bank_get,
    bank_list_unserved,
    bank_update_payload,
    get_prefetch_enabled,
    get_prefetch_target,
    get_profile,
    payload_has_audio,
)
from app.gemini_ielts import IeltsGeminiEngine


class BankWorker:
    """Handles on-demand non-blocking TTS audio generation and gentle background prefetching."""

    def __init__(self, engine: IeltsGeminiEngine) -> None:
        self._engine = engine
        self._audio_queue: queue.Queue[int] = queue.Queue()
        self._in_progress: set[int] = set()
        self._failed_audio: dict[int, str] = {}
        self._lock = threading.Lock()
        self._stop_event = threading.Event()
        self._wake_event = threading.Event()
        self._thread: threading.Thread | None = None
        self._last_error: str = ""
        self._cooldown_until: float = 0.0

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._run_loop, name="ielts-bank-worker", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop_event.set()
        self._wake_event.set()

    def wake(self) -> None:
        self._cooldown_until = 0.0
        self._last_error = ""
        self._wake_event.set()

    def status(self) -> dict[str, Any]:
        with self._lock:
            pending_count = len(self._in_progress) + self._audio_queue.qsize()
        return {
            "enabled": get_prefetch_enabled(),
            "target_per_bucket": get_prefetch_target(),
            "audio_jobs_pending": pending_count,
            "last_error": self._last_error,
        }

    def enqueue_audio(self, bank_id: int) -> bool:
        """Schedule TTS audio generation for a bank item without blocking the HTTP request."""
        if not self._engine.has_api_key:
            return False
        with self._lock:
            if bank_id in self._in_progress:
                return True
            self._failed_audio.pop(bank_id, None)
            self._in_progress.add(bank_id)
        self._audio_queue.put(bank_id)
        self._wake_event.set()
        return True

    def is_audio_pending(self, bank_id: int) -> bool:
        with self._lock:
            return bank_id in self._in_progress

    def get_audio_error(self, bank_id: int) -> str | None:
        with self._lock:
            return self._failed_audio.get(bank_id)

    def _generate_audio_for_item(self, bank_id: int) -> None:
        try:
            item = bank_get(bank_id, mark_served=False)
            if not item:
                return
            skill = item["skill"]
            payload = item["payload"]
            if payload_has_audio(skill, payload):
                return

            changed = False
            if skill == "listening":
                url = self._engine.synthesize_dialogue(payload.get("dialogue", []))
                if url:
                    payload["audio_url"] = url
                    payload.pop("audio_warning", None)
                    changed = True
            elif skill == "speaking":
                spoken = (
                    (payload.get("examiner_intro") or "")
                    + " "
                    + " ".join(payload.get("questions") or [])
                ).strip()
                url = self._engine.synthesize_single_speaker(spoken, voice="Kore")
                if url:
                    payload["audio_url"] = url
                    payload.pop("audio_warning", None)
                    changed = True
            elif skill == "placement":
                l_part = payload.get("listening") or {}
                s_part = payload.get("speaking") or {}
                if not l_part.get("audio_url"):
                    l_url = self._engine.synthesize_dialogue(l_part.get("dialogue", []))
                    if l_url:
                        l_part["audio_url"] = l_url
                        l_part.pop("audio_warning", None)
                        changed = True
                if not s_part.get("audio_url"):
                    sp_text = (
                        "Let's talk about "
                        + str(s_part.get("topic", "this topic"))
                        + ". "
                        + " ".join(f"Question {i+1}: {q}" for i, q in enumerate(s_part.get("questions") or []))
                    )
                    s_url = self._engine.synthesize_single_speaker(sp_text, voice="Kore")
                    if s_url:
                        s_part["audio_url"] = s_url
                        changed = True

            if changed:
                bank_update_payload(bank_id, payload)
                self._last_error = ""
        except Exception as exc:
            msg = str(exc)[:300]
            self._last_error = msg
            with self._lock:
                self._failed_audio[bank_id] = msg
            # Back off prefetching on API error so we don't spam invalid/rate-limited keys
            self._cooldown_until = time.time() + 180
        finally:
            with self._lock:
                self._in_progress.discard(bank_id)

    def _prefetch_one_step(self) -> bool:
        """Warm audio for 1 unserved seed item OR generate 1 fresh AI item if a bucket is empty."""
        if not get_prefetch_enabled() or not self._engine.has_api_key:
            return False
        if time.time() < self._cooldown_until:
            return False

        # Priority 1: pre-warm TTS audio for unserved placement/listening/speaking items
        for item in bank_list_unserved(("placement", "listening", "speaking"))[:6]:
            if not payload_has_audio(item["skill"], item["payload"]):
                self._generate_audio_for_item(int(item["id"]))
                return True

        # Priority 2: top up empty buckets with fresh AI exercises
        profile = get_profile()
        exam_type = profile.get("exam_type", "Academic")
        target = get_prefetch_target()
        target_band = float(profile.get("target_band") or 6.5)

        buckets: list[tuple[str, str]] = [
            ("listening", "Part 1"),
            ("reading", exam_type),
            ("writing", "Task 2"),
            ("speaking", "Part 1"),
            ("speaking", "Part 2"),
        ]
        for skill, subtype in buckets:
            if self._stop_event.is_set() or not self._audio_queue.empty():
                return False
            if bank_count_unserved(skill, subtype) < target:
                try:
                    if skill == "listening":
                        ex = self._engine.generate_listening_exercise(
                            part=subtype, target_band=target_band, with_audio=True
                        )
                    elif skill == "reading":
                        ex = self._engine.generate_reading_exercise(
                            exam_type=subtype, target_band=target_band
                        )
                    elif skill == "writing":
                        ex = self._engine.generate_writing_prompt(
                            task_type=subtype, exam_type=exam_type, target_band=target_band
                        )
                    elif skill == "speaking":
                        ex = self._engine.generate_speaking_prompt(
                            part=subtype, target_band=target_band, with_audio=True
                        )
                    else:
                        continue
                    bank_add(skill, subtype, ex, source="ai", served=False)
                    self._last_error = ""
                    return True
                except Exception as exc:
                    self._last_error = str(exc)[:300]
                    self._cooldown_until = time.time() + 180
                    return False
        return False

    def _run_loop(self) -> None:
        # Short initial delay so server startup stays instant
        self._wake_event.wait(timeout=3.0)
        while not self._stop_event.is_set():
            self._wake_event.clear()

            # Drain urgent on-demand audio queue first
            processed_audio = False
            while not self._stop_event.is_set():
                try:
                    bank_id = self._audio_queue.get_nowait()
                except queue.Empty:
                    break
                processed_audio = True
                self._generate_audio_for_item(bank_id)

            if processed_audio:
                continue

            # Gently do at most 1 background prefetch item, then sleep
            did_work = self._prefetch_one_step()
            self._wake_event.wait(timeout=12.0 if did_work else 45.0)
