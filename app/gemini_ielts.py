"""Gemini API engine for IELTS Placement Test, 4-Skill Labs, TTS, STT, and 1-on-1 Tutoring."""

from __future__ import annotations

import base64
import io
import json
import re
import tempfile
import time
import uuid
import wave
from pathlib import Path
from typing import Any

from google import genai

from app.config import AUDIO_DIR, load_api_key, load_model_name, round_ielts_band


def _ensure_wav_bytes(raw: bytes) -> bytes:
    """Wrap raw 24kHz 16-bit mono PCM into RIFF WAV if header is missing."""
    if raw[:4] == b"RIFF":
        return raw
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(raw)
    return buf.getvalue()


def _parse_json_output(text: str) -> dict[str, Any]:
    cleaned = (text or "").strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    return json.loads(cleaned)


def matches_answer(value: str, expected: str, multiple: bool = False) -> bool:
    def normalize(text):
        return " ".join(re.sub(r"[^\w\s]", "", text.casefold()).split())

    if multiple:
        selected = sorted(normalize(part) for part in value.split("|"))
        return selected == sorted(normalize(part) for part in expected.split("|"))
    answer = normalize(value)
    return bool(answer) and (answer == normalize(expected) or
                             any(answer == normalize(option) for option in expected.split(" / ")))


def estimate_objective_band(correct_count: int, total: int) -> float:
    """Realistic IELTS Listening/Reading band conversion (1.0 - 9.0, no artificial 4.0 floor)."""
    if total <= 0 or correct_count <= 0:
        return 1.0
    ratio = max(0.0, min(1.0, correct_count / float(total)))
    # Anchors aligned closely with IELTS 40-question raw-to-band conversion
    anchors = [
        (0.00, 1.0),
        (0.10, 2.5),
        (0.20, 3.5),
        (0.30, 4.0),
        (0.40, 4.5),
        (0.50, 5.5),
        (0.60, 6.0),
        (0.70, 6.5),
        (0.76, 7.0),
        (0.83, 7.5),
        (0.90, 8.0),
        (0.95, 8.5),
        (1.00, 9.0),
    ]
    for i in range(len(anchors) - 1):
        r0, b0 = anchors[i]
        r1, b1 = anchors[i + 1]
        if r0 <= ratio <= r1:
            t = (ratio - r0) / max(1e-9, r1 - r0)
            return round_ielts_band(b0 + t * (b1 - b0))
    return 9.0


class IeltsGeminiEngine:
    """Central Gemini API service for the personal IELTS Tutor web app."""

    def __init__(self) -> None:
        self._api_key = load_api_key()
        self._model = load_model_name()
        self._client: genai.Client | None = None
        self._beta_client: genai.Client | None = None
        self._tutor_interactions: dict[int, str] = {}
        self._rate_limited_until: dict[str, float] = {}

    @property
    def has_api_key(self) -> bool:
        return bool(self._api_key)

    @property
    def model(self) -> str:
        return self._model

    def refresh_config(self, api_key: str | None = None, model: str | None = None) -> None:
        if api_key is not None:
            cleaned = api_key.strip()
            if cleaned != self._api_key:
                self._api_key = cleaned
                self._client = None
                self._beta_client = None
        if model is not None and model.strip():
            self._model = model.strip()

    def _get_client(self) -> genai.Client:
        if not self._api_key:
            raise ValueError(
                "Chưa có GEMINI_API_KEY. Hãy bấm biểu tượng Cài đặt (⚙) ở góc trên phải để nhập khóa API từ Google AI Studio."
            )
        if self._client is None:
            self._client = genai.Client(
                api_key=self._api_key,
                http_options={"timeout": 45000, "retry_options": {"attempts": 1}},
            )
        return self._client

    def _get_beta_client(self) -> genai.Client:
        if not self._api_key:
            raise ValueError(
                "Chưa có GEMINI_API_KEY. Hãy bấm biểu tượng Cài đặt (⚙) ở góc trên phải để nhập khóa API từ Google AI Studio."
            )
        if self._beta_client is None:
            self._beta_client = genai.Client(
                api_key=self._api_key,
                http_options={"api_version": "v1beta", "timeout": 45000, "retry_options": {"attempts": 1}},
            )
        return self._beta_client

    def _model_candidates(self) -> list[str]:
        now = time.time()
        ordered = [
            self._model,
            "gemini-3.5-flash-lite",
            "gemini-3.1-flash-lite",
            "gemini-4-carbon",
            "gemini-4-hydrogen",
        ]
        seen: set[str] = set()
        ready: list[str] = []
        cooling: list[str] = []
        for m in ordered:
            if m and m not in seen:
                seen.add(m)
                if self._rate_limited_until.get(m, 0.0) > now:
                    cooling.append(m)
                else:
                    ready.append(m)
        return ready + cooling

    def _mark_rate_limited(self, model_name: str, exc: Exception | None = None) -> None:
        txt = str(exc or "").lower()
        # Daily limit -> cool for 10 min; per-minute RPM limit -> cool for 20s only
        duration = 600 if ("per day" in txt or "rpd" in txt or "17h" in txt) else 25
        self._rate_limited_until[model_name] = time.time() + duration

    @staticmethod
    def _is_rate_limit_or_unavailable(exc: Exception) -> bool:
        txt = str(exc).lower()
        return any(
            k in txt
            for k in (
                "429",
                "too_many_requests",
                "rate limit",
                "resource_exhausted",
                "quota",
                "overloaded",
                "503",
            )
        )

    def _create_json(
        self,
        prompt_input: Any,
        schema: dict[str, Any],
        system_instruction: str,
    ) -> dict[str, Any]:
        client = self._get_client()
        last_exc: Exception | None = None
        for model_name in self._model_candidates():
            try:
                interaction = client.interactions.create(
                    model=model_name,
                    input=prompt_input,
                    system_instruction=system_instruction,
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": schema,
                    },
                )
                return _parse_json_output(interaction.output_text or "{}")
            except Exception as exc:
                last_exc = exc
                if self._is_rate_limit_or_unavailable(exc) or ("404" in str(exc) and "model" in str(exc).lower()):
                    self._mark_rate_limited(model_name, exc)
                    continue
                raise
        assert last_exc is not None
        raise last_exc

    # ------------------------------------------------------------------ Audio (TTS & STT)

    def _extract_audio_bytes(self, interaction: Any) -> bytes:
        output_audio = getattr(interaction, "output_audio", None)
        if output_audio is not None and getattr(output_audio, "data", None):
            data = output_audio.data
            raw = data if isinstance(data, bytes) else base64.b64decode(data)
            return _ensure_wav_bytes(raw)
        for step in getattr(interaction, "steps", None) or []:
            if getattr(step, "type", None) == "model_output":
                for item in getattr(step, "content", None) or []:
                    if getattr(item, "type", None) == "audio" and getattr(item, "data", None):
                        data = item.data
                        raw = data if isinstance(data, bytes) else base64.b64decode(data)
                        return _ensure_wav_bytes(raw)
        return b""

    def synthesize_single_speaker(
        self,
        text: str,
        voice: str = "Kore",
        style: str = "clear British IELTS examiner, calm natural pace",
    ) -> str | None:
        """Synthesize English speech to a local WAV file and return its /api/audio URL."""
        cleaned = re.sub(r"[#*_`]+", "", text or "").strip()
        if not cleaned:
            return None
        client = self._get_beta_client()
        last_exc: Exception | None = None
        interaction = None
        for tts_model in ("gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"):
            try:
                interaction = client.interactions.create(
                    model=tts_model,
                    input=[
                        {
                            "type": "user_input",
                            "content": [
                                {
                                    "type": "text",
                                    "text": cleaned[:2400],
                                    "annotations": [
                                        {
                                            "type": "speech_metadata",
                                            "style": style,
                                        }
                                    ],
                                }
                            ],
                        }
                    ],
                    response_format={"type": "audio"},
                    generation_config={"speech_config": [{"voice": voice}]},
                )
                break
            except Exception as exc:
                last_exc = exc
                if self._is_rate_limit_or_unavailable(exc):
                    continue
                raise
        if interaction is None and last_exc is not None:
            raise last_exc
        wav_bytes = self._extract_audio_bytes(interaction)
        if not wav_bytes:
            return None
        filename = f"tts_{uuid.uuid4().hex[:12]}.wav"
        (AUDIO_DIR / filename).write_bytes(wav_bytes)
        return f"/api/audio/{filename}"

    def synthesize_dialogue(
        self,
        turns: list[dict[str, str]],
        voices: list[str] | None = None,
    ) -> str | None:
        """Synthesize multi-speaker IELTS Listening dialogue via gemini-3.8-flash-tts."""
        if not turns:
            return None

        voice_pool = voices or ["Kore", "Puck", "Aoede", "Charon"]
        speaker_names: list[str] = []
        for t in turns:
            sp = (t.get("speaker") or "Speaker").strip()
            if sp not in speaker_names:
                speaker_names.append(sp)

        if len(speaker_names) <= 1:
            joined = " ".join(t.get("text", "") for t in turns)
            return self.synthesize_single_speaker(
                joined,
                voice=voice_pool[0],
                style="clear IELTS listening narrator, crisp pronunciation, natural pace",
            )

        # Limit to 2 speakers for crisp IELTS dialogue audio
        speaker_map = {
            speaker_names[0]: speaker_names[0],
            speaker_names[1]: speaker_names[1],
        }
        content_blocks = []
        for t in turns:
            sp = (t.get("speaker") or speaker_names[0]).strip()
            assigned = speaker_map.get(sp, speaker_names[0])
            line = (t.get("text") or "").strip()
            if not line:
                continue
            content_blocks.append(
                {
                    "type": "text",
                    "text": line,
                    "annotations": [
                        {
                            "type": "speech_metadata",
                            "speaker": assigned,
                            "style": t.get("style") or "natural conversational IELTS listening accent",
                        }
                    ],
                }
            )

        client = self._get_beta_client()
        last_exc: Exception | None = None
        interaction = None
        for tts_model in ("gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"):
            try:
                interaction = client.interactions.create(
                    model=tts_model,
                    input=[{"type": "user_input", "content": content_blocks}],
                    response_format={"type": "audio"},
                    generation_config={
                        "speech_config": {
                            "speakers": [
                                {"speaker": speaker_names[0], "voice": voice_pool[0]},
                                {"speaker": speaker_names[1], "voice": voice_pool[1]},
                            ]
                        }
                    },
                )
                break
            except Exception as exc:
                last_exc = exc
                if self._is_rate_limit_or_unavailable(exc):
                    continue
                raise
        if interaction is None and last_exc is not None:
            raise last_exc
        wav_bytes = self._extract_audio_bytes(interaction)
        if not wav_bytes:
            return None
        filename = f"listen_{uuid.uuid4().hex[:12]}.wav"
        (AUDIO_DIR / filename).write_bytes(wav_bytes)
        return f"/api/audio/{filename}"

    def transcribe_audio_bytes(self, audio_bytes: bytes, suffix: str = ".webm") -> str:
        """Transcribe browser microphone recording using gemini-3.5-transcribe (v1beta)."""
        client = self._get_beta_client()
        ext = suffix if suffix.startswith(".") else f".{suffix}"
        tmp = tempfile.NamedTemporaryFile(prefix="ielts_mic_", suffix=ext, delete=False)
        tmp_path = Path(tmp.name)
        tmp.write(audio_bytes)
        tmp.close()

        uploaded = None
        try:
            uploaded = client.files.upload(file=str(tmp_path))
            interaction = client.interactions.create(
                model="gemini-3.5-transcribe",
                input=[
                    {
                        "type": "audio",
                        "uri": uploaded.uri,
                        "mime_type": uploaded.mime_type or "audio/webm",
                    }
                ],
            )
            return (getattr(interaction, "output_text", None) or "").strip()
        finally:
            tmp_path.unlink(missing_ok=True)
            if uploaded is not None and getattr(uploaded, "name", None):
                try:
                    client.files.delete(name=uploaded.name)
                except Exception:
                    pass

    # ------------------------------------------------------------------ 1. Placement Test

    def generate_placement_test(self, exam_type: str = "Academic", with_audio: bool = True) -> dict[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "listening": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "context_vi": {"type": "string"},
                        "dialogue": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "speaker": {"type": "string"},
                                    "text": {"type": "string"},
                                },
                                "required": ["speaker", "text"],
                            },
                        },
                        "questions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "string"},
                                    "question": {"type": "string"},
                                    "options": {"type": "array", "items": {"type": "string"}},
                                    "correct_answer": {"type": "string"},
                                    "explanation_vi": {"type": "string"},
                                },
                                "required": ["id", "question", "options", "correct_answer", "explanation_vi"],
                            },
                        },
                    },
                    "required": ["title", "context_vi", "dialogue", "questions"],
                },
                "reading": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "passage": {"type": "string"},
                        "questions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "string"},
                                    "qtype": {"type": "string"},
                                    "question": {"type": "string"},
                                    "options": {"type": "array", "items": {"type": "string"}},
                                    "correct_answer": {"type": "string"},
                                    "explanation_vi": {"type": "string"},
                                },
                                "required": ["id", "qtype", "question", "options", "correct_answer", "explanation_vi"],
                            },
                        },
                    },
                    "required": ["title", "passage", "questions"],
                },
                "writing": {
                    "type": "object",
                    "properties": {
                        "prompt": {"type": "string"},
                        "guidance_vi": {"type": "string"},
                        "min_words": {"type": "integer"},
                    },
                    "required": ["prompt", "guidance_vi", "min_words"],
                },
                "speaking": {
                    "type": "object",
                    "properties": {
                        "topic": {"type": "string"},
                        "questions": {"type": "array", "items": {"type": "string"}},
                        "guidance_vi": {"type": "string"},
                    },
                    "required": ["topic", "questions", "guidance_vi"],
                },
            },
            "required": ["listening", "reading", "writing", "speaking"],
        }

        prompt = (
            f"Create a compact, authentic IELTS {exam_type} 4-skill Diagnostic Placement Test to accurately "
            "diagnose a learner anywhere between Band 4.0 and Band 8.5.\n"
            "Requirements:\n"
            "1. LISTENING: A realistic 2-speaker IELTS dialogue (6 to 8 short turns, ~120 words total, natural British/Australian style with 1 subtle distractor). "
            "Create exactly 4 multiple-choice questions (4 options each, options labeled A, B, C, D; correct_answer must be the exact option string).\n"
            "2. READING: A well-written 220-word passage suitable for IELTS "
            f"{exam_type} with mixed difficulty (B1 to C1 vocabulary). Create exactly 4 questions: "
            "2 True/False/Not Given (options: ['TRUE', 'FALSE', 'NOT GIVEN']) and 2 Multiple Choice (4 options).\n"
            "3. WRITING: One clear IELTS mini-essay prompt asking the candidate to write 80-130 words expressing and supporting an opinion.\n"
            "4. SPEAKING: One relatable IELTS topic with 3 progressive questions (from Band 5 personal question to Band 7.5 abstract follow-up).\n"
            "Write all context_vi, explanation_vi, and guidance_vi fields in clear, encouraging Vietnamese."
        )

        test_data = self._create_json(
            prompt,
            schema,
            system_instruction="You are a certified senior IELTS examiner designing an accurate diagnostic placement test.",
        )

        # Synthesize real Listening dialogue audio & Speaking examiner audio
        if with_audio:
            try:
                test_data["listening"]["audio_url"] = self.synthesize_dialogue(
                    test_data["listening"].get("dialogue", [])
                )
            except Exception as exc:
                test_data["listening"]["audio_url"] = None
                test_data["listening"]["audio_warning"] = str(exc)

            try:
                sp_text = "Let's talk about " + test_data["speaking"]["topic"] + ". " + " ".join(
                    f"Question {i+1}: {q}" for i, q in enumerate(test_data["speaking"]["questions"])
                )
                test_data["speaking"]["audio_url"] = self.synthesize_single_speaker(sp_text)
            except Exception:
                test_data["speaking"]["audio_url"] = None
        else:
            test_data["listening"]["audio_url"] = None
            test_data["speaking"]["audio_url"] = None

        return test_data

    def evaluate_placement_test(
        self,
        test_data: dict[str, Any],
        listening_answers: dict[str, str],
        reading_answers: dict[str, str],
        writing_answer: str,
        speaking_transcript: str,
        target_band: float,
        exam_type: str,
    ) -> dict[str, Any]:
        # Objective scoring for Listening & Reading
        def _grade_mc(questions: list[dict[str, Any]], user_ans: dict[str, str]) -> tuple[int, int, list[dict[str, Any]]]:
            correct = 0
            details = []
            for q in questions:
                qid = str(q["id"])
                picked = (user_ans.get(qid) or "").strip()
                expected = str(q["correct_answer"]).strip()
                ok = picked.lower() == expected.lower() or (
                    len(picked) >= 1 and expected.startswith(picked)
                )
                if ok:
                    correct += 1
                details.append({
                    "id": qid,
                    "question": q["question"],
                    "user_answer": picked or "(Bỏ trống)",
                    "correct_answer": expected,
                    "is_correct": ok,
                    "explanation_vi": q.get("explanation_vi", ""),
                })
            return correct, len(questions), details

        l_ok, l_total, l_details = _grade_mc(test_data["listening"]["questions"], listening_answers)
        r_ok, r_total, r_details = _grade_mc(test_data["reading"]["questions"], reading_answers)

        schema = {
            "type": "object",
            "properties": {
                "listening_band": {"type": "number"},
                "reading_band": {"type": "number"},
                "writing_band": {"type": "number"},
                "speaking_band": {"type": "number"},
                "overall_band": {"type": "number"},
                "cefr_level": {"type": "string"},
                "summary_vi": {"type": "string"},
                "skill_feedback": {
                    "type": "object",
                    "properties": {
                        "listening": {"type": "string"},
                        "reading": {"type": "string"},
                        "writing": {"type": "string"},
                        "speaking": {"type": "string"},
                    },
                    "required": ["listening", "reading", "writing", "speaking"],
                },
                "priority_weaknesses": {"type": "array", "items": {"type": "string"}},
                "roadmap": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "week": {"type": "string"},
                            "focus": {"type": "string"},
                            "tasks": {"type": "array", "items": {"type": "string"}},
                        },
                        "required": ["week", "focus", "tasks"],
                    },
                },
                "starter_vocab": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "meaning_vi": {"type": "string"},
                            "example": {"type": "string"},
                            "band_level": {"type": "string"},
                        },
                        "required": ["word", "ipa", "meaning_vi", "example", "band_level"],
                    },
                },
            },
            "required": [
                "listening_band",
                "reading_band",
                "writing_band",
                "speaking_band",
                "overall_band",
                "cefr_level",
                "summary_vi",
                "skill_feedback",
                "priority_weaknesses",
                "roadmap",
                "starter_vocab",
            ],
        }

        eval_prompt = (
            f"Evaluate this IELTS {exam_type} 4-skill diagnostic test honestly and accurately (target band: {target_band}).\n"
            f"- Listening objective result: {l_ok}/{l_total} correct. Details: {json.dumps(l_details, ensure_ascii=False)}\n"
            f"- Reading objective result: {r_ok}/{r_total} correct. Details: {json.dumps(r_details, ensure_ascii=False)}\n"
            f"- Writing prompt: {test_data['writing']['prompt']}\n"
            f"- Candidate Writing answer:\n{writing_answer or '(Candidate left blank)'}\n\n"
            f"- Speaking questions: {test_data['speaking']['questions']}\n"
            f"- Candidate Speaking transcript:\n{speaking_transcript or '(Candidate left blank)'}\n\n"
            "Rules:\n"
            "- Be realistic with IELTS Band scoring (0.5 steps from 3.5 to 8.5). If Writing or Speaking is blank or only 1 sentence, score it low honestly (3.5-4.5).\n"
            "- Write summary_vi, skill_feedback, priority_weaknesses, and roadmap in clear, motivating Vietnamese.\n"
            "- Create a concrete 4-week roadmap (4 objects in roadmap, 3 actionable tasks per week) tailored to bridge the gap from their diagnosed bands to their target band.\n"
            "- Suggest 5 high-value IELTS vocabulary items (starter_vocab) appropriate for their next band jump."
        )

        report = self._create_json(
            eval_prompt,
            schema,
            system_instruction="You are an experienced Vietnamese-speaking IELTS examiner and academic coach.",
        )

        report["listening_band"] = round_ielts_band(report["listening_band"])
        report["reading_band"] = round_ielts_band(report["reading_band"])
        report["writing_band"] = round_ielts_band(report["writing_band"])
        report["speaking_band"] = round_ielts_band(report["speaking_band"])
        report["overall_band"] = round_ielts_band(
            (report["listening_band"] + report["reading_band"] + report["writing_band"] + report["speaking_band"]) / 4.0
        )
        report["listening_details"] = l_details
        report["reading_details"] = r_details
        return report

    # ------------------------------------------------------------------ 2. Listening Lab

    def generate_listening_exercise(
        self,
        part: str = "Part 1",
        target_band: float = 6.5,
        topic: str = "",
        with_audio: bool = True,
    ) -> dict[str, Any]:
        part_desc = {
            "Part 1": "Part 1: Everyday social conversation between 2 speakers (e.g. booking, accommodation, club registration) with dates, numbers, and self-correction distractors.",
            "Part 2": "Part 2: Everyday social monologue by 1 speaker (e.g. local facility tour, event announcement, museum guide).",
            "Part 3": "Part 3: Academic discussion between 2 students/tutor about a research assignment or project, with opinions, agreement/disagreement distractors.",
            "Part 4": "Part 4: Academic university lecture monologue by 1 professor on science, history, environment, or psychology.",
        }.get(part, "Part 1: Everyday IELTS dialogue.")

        schema = {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "part": {"type": "string"},
                "context_vi": {"type": "string"},
                "dialogue": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "speaker": {"type": "string"},
                            "text": {"type": "string"},
                            "style": {"type": "string"},
                        },
                        "required": ["speaker", "text"],
                    },
                },
                "questions": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                            "qtype": {"type": "string"},
                            "question": {"type": "string"},
                            "options": {"type": "array", "items": {"type": "string"}},
                            "correct_answer": {"type": "string"},
                            "paraphrase_note_vi": {"type": "string"},
                        },
                        "required": ["id", "qtype", "question", "options", "correct_answer", "paraphrase_note_vi"],
                    },
                },
                "key_vocab": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "meaning_vi": {"type": "string"},
                            "example": {"type": "string"},
                            "band_level": {"type": "string"},
                        },
                        "required": ["word", "ipa", "meaning_vi", "example", "band_level"],
                    },
                },
            },
            "required": ["title", "part", "context_vi", "dialogue", "questions", "key_vocab"],
        }

        topic_clause = f"Topic focus: {topic}." if topic.strip() else "Choose an authentic, fresh IELTS topic."
        prompt = (
            f"Generate an authentic IELTS Listening practice exercise.\n"
            f"{part_desc}\n"
            f"Target difficulty: Band {target_band}. {topic_clause}\n"
            "- Transcript length: ~180-240 words (6-10 natural turns for dialogue, or 4-5 clear spoken paragraphs for monologue).\n"
            "- Create exactly 5 questions matching the order information appears in the audio: mix of Multiple Choice (4 options) and Short Answer/Gap-fill (options: [] for gap-fill, answer max 2 words/number).\n"
            "- Include realistic IELTS distractors (speaker changes their mind or corrects a detail) and explain them clearly in paraphrase_note_vi (Vietnamese).\n"
            "- Include 4 useful IELTS vocabulary items in key_vocab."
        )

        exercise = self._create_json(
            prompt,
            schema,
            system_instruction="You are an expert IELTS Listening test writer.",
        )

        if with_audio:
            try:
                exercise["audio_url"] = self.synthesize_dialogue(exercise.get("dialogue", []))
            except Exception as exc:
                exercise["audio_url"] = None
                exercise["audio_warning"] = str(exc)
        else:
            exercise["audio_url"] = None

        return exercise

    def grade_listening(self, exercise: dict[str, Any], answers: dict[str, str]) -> dict[str, Any]:
        questions = exercise.get("questions", [])
        correct_count = 0
        details = []
        for q in questions:
            qid = str(q["id"])
            user_val = (answers.get(qid) or "").strip()
            expected = str(q["correct_answer"]).strip()
            is_ok = matches_answer(user_val, expected, q.get("qtype") == "Multiple Answer")
            if is_ok:
                correct_count += 1
            details.append({
                "id": qid,
                "question": q["question"],
                "user_answer": user_val or "(Bỏ trống)",
                "correct_answer": expected,
                "is_correct": is_ok,
                "explanation_vi": q.get("paraphrase_note_vi", ""),
            })

        total_q = max(1, len(questions))
        band = estimate_objective_band(correct_count, total_q)
        short_note = (
            " (Điểm ước lượng từ bài luyện ngắn; hãy thử đề Level 3 đủ 10 câu/Part trong Kho đề để đo sức bền sát thi thật!)"
            if len(questions) < 8
            else ""
        )
        return {
            "correct_count": correct_count,
            "total": len(questions),
            "band_score": band,
            "is_short_practice": len(questions) < 8,
            "details": details,
            "summary_vi": (
                f"Bạn làm đúng {correct_count}/{len(questions)} câu (~Band {band:.1f}).{short_note} "
                "Hãy bật Transcript bên dưới và xem các bẫy nhiễu (distractors) để cải thiện độ chính xác khi nghe nhé!"
            ),
            "key_vocab": exercise.get("key_vocab", []),
        }

    # ------------------------------------------------------------------ 3. Reading Lab

    def generate_reading_exercise(
        self,
        exam_type: str = "Academic",
        target_band: float = 6.5,
        topic: str = "",
        custom_passage: str = "",
    ) -> dict[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "passage": {"type": "string"},
                "questions": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "string"},
                            "qtype": {"type": "string"},
                            "question": {"type": "string"},
                            "options": {"type": "array", "items": {"type": "string"}},
                            "correct_answer": {"type": "string"},
                            "evidence_quote": {"type": "string"},
                            "explanation_vi": {"type": "string"},
                        },
                        "required": [
                            "id",
                            "qtype",
                            "question",
                            "options",
                            "correct_answer",
                            "evidence_quote",
                            "explanation_vi",
                        ],
                    },
                },
                "key_vocab": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "meaning_vi": {"type": "string"},
                            "example": {"type": "string"},
                            "band_level": {"type": "string"},
                        },
                        "required": ["word", "ipa", "meaning_vi", "example", "band_level"],
                    },
                },
            },
            "required": ["title", "passage", "questions", "key_vocab"],
        }

        if custom_passage.strip():
            prompt = (
                f"Use the following passage verbatim as the reading passage and create 6 authentic IELTS {exam_type} questions "
                f"at Band {target_band} level (2 True/False/Not Given, 2 Multiple Choice, 2 Short Answer / Fill in 1-2 words with options: []):\n\n"
                f"{custom_passage.strip()}\n\n"
                "Provide exact evidence_quote from the passage, Vietnamese explanation_vi highlighting paraphrases, and 5 key_vocab items."
            )
        else:
            topic_clause = f"Topic: {topic}." if topic.strip() else "Pick an engaging authentic IELTS topic."
            prompt = (
                f"Create an authentic IELTS {exam_type} Reading passage (~380-450 words, divided into labeled paragraphs A, B, C, D) "
                f"calibrated for Band {target_band}. {topic_clause}\n"
                "Create exactly 6 authentic IELTS questions:\n"
                "- 2 True/False/Not Given (options: ['TRUE', 'FALSE', 'NOT GIVEN'])\n"
                "- 2 Multiple Choice (4 options)\n"
                "- 2 Short Answer / Sentence Completion (1-2 words from the passage, options: [])\n"
                "Include exact evidence_quote from the text, detailed Vietnamese explanation_vi showing paraphrase pairs, and 5 high-value key_vocab items."
            )

        return self._create_json(
            prompt,
            schema,
            system_instruction="You are a senior IELTS Reading item writer.",
        )

    def grade_reading(self, exercise: dict[str, Any], answers: dict[str, str]) -> dict[str, Any]:
        questions = exercise.get("questions", [])
        correct_count = 0
        details = []
        for q in questions:
            qid = str(q["id"])
            user_val = (answers.get(qid) or "").strip()
            expected = str(q["correct_answer"]).strip()
            is_ok = matches_answer(user_val, expected, q.get("qtype") == "Multiple Answer")
            if is_ok:
                correct_count += 1
            details.append({
                "id": qid,
                "qtype": q.get("qtype", ""),
                "question": q["question"],
                "user_answer": user_val or "(Bỏ trống)",
                "correct_answer": expected,
                "is_correct": is_ok,
                "evidence_quote": q.get("evidence_quote", ""),
                "explanation_vi": q.get("explanation_vi", ""),
            })

        total_q = max(1, len(questions))
        band = estimate_objective_band(correct_count, total_q)
        short_note = (
            " (Điểm ước lượng từ bài luyện ngắn; hãy thử đề Level 2–3 dài 450–720 từ trong Kho đề để luyện Skimming/Scanning sát thi thật!)"
            if len(questions) < 8
            else ""
        )
        return {
            "correct_count": correct_count,
            "total": len(questions),
            "band_score": band,
            "is_short_practice": len(questions) < 8,
            "details": details,
            "summary_vi": (
                f"Bạn đạt {correct_count}/{len(questions)} câu (~Band {band:.1f}).{short_note} "
                "Hãy xem kỹ câu trích dẫn chứng (Evidence) và cách đề paraphrase từ khóa ở từng câu nhé!"
            ),
            "key_vocab": exercise.get("key_vocab", []),
        }

    # ------------------------------------------------------------------ 4. Writing Lab

    def generate_writing_prompt(
        self,
        task_type: str = "Task 2",
        exam_type: str = "Academic",
        target_band: float = 6.5,
        topic: str = "",
    ) -> dict[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "task_type": {"type": "string"},
                "prompt": {"type": "string"},
                "min_words": {"type": "integer"},
                "time_minutes": {"type": "integer"},
                "outline_tips_vi": {"type": "array", "items": {"type": "string"}},
                "useful_vocab": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["title", "task_type", "prompt", "min_words", "time_minutes", "outline_tips_vi", "useful_vocab"],
        }

        topic_clause = f"Topic preference: {topic}." if topic.strip() else "Pick a current, high-frequency IELTS Writing theme."
        prompt = (
            f"Generate 1 authentic IELTS {exam_type} Writing {task_type} prompt for a learner aiming for Band {target_band}. {topic_clause}\n"
            "- If Task 1 Academic: provide a complete clear data table or structured numerical dataset right inside the prompt so the learner can write a real Task 1 report without missing data (or tell them they can also upload their own chart image).\n"
            "- If Task 1 General Training: provide a realistic IELTS letter prompt with 3 bullet points.\n"
            "- If Task 2: provide a genuine IELTS essay question (Opinion / Discussion / Problem-Solution / Advantages-Disadvantages).\n"
            "- Give 4 concise outline_tips_vi in Vietnamese and 6 useful_vocab collocations."
        )

        return self._create_json(
            prompt,
            schema,
            system_instruction="You are a certified IELTS Writing examiner and tutor.",
        )

    def grade_writing(
        self,
        task_type: str,
        prompt_text: str,
        essay: str,
        target_band: float = 7.0,
        chart_bytes: bytes | None = None,
        chart_mime: str | None = None,
    ) -> dict[str, Any]:
        word_count = len(re.findall(r"\b\w+(?:'\w+)?\b", essay or ""))
        schema = {
            "type": "object",
            "properties": {
                "overall_band": {"type": "number"},
                "criteria": {
                    "type": "object",
                    "properties": {
                        "task_response": {"type": "number"},
                        "coherence_cohesion": {"type": "number"},
                        "lexical_resource": {"type": "number"},
                        "grammatical_range": {"type": "number"},
                    },
                    "required": ["task_response", "coherence_cohesion", "lexical_resource", "grammatical_range"],
                },
                "criteria_comments_vi": {
                    "type": "object",
                    "properties": {
                        "task_response": {"type": "string"},
                        "coherence_cohesion": {"type": "string"},
                        "lexical_resource": {"type": "string"},
                        "grammatical_range": {"type": "string"},
                    },
                    "required": ["task_response", "coherence_cohesion", "lexical_resource", "grammatical_range"],
                },
                "strengths_vi": {"type": "array", "items": {"type": "string"}},
                "improvements_vi": {"type": "array", "items": {"type": "string"}},
                "corrections": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "original": {"type": "string"},
                            "corrected": {"type": "string"},
                            "explanation_vi": {"type": "string"},
                        },
                        "required": ["original", "corrected", "explanation_vi"],
                    },
                },
                "upgraded_essay": {"type": "string"},
                "vocab_suggestions": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "meaning_vi": {"type": "string"},
                            "example": {"type": "string"},
                            "band_level": {"type": "string"},
                        },
                        "required": ["word", "ipa", "meaning_vi", "example", "band_level"],
                    },
                },
            },
            "required": [
                "overall_band",
                "criteria",
                "criteria_comments_vi",
                "strengths_vi",
                "improvements_vi",
                "corrections",
                "upgraded_essay",
                "vocab_suggestions",
            ],
        }

        if target_band <= 6.0:
            rewrite_level = "Band 6.0–6.5"
            rewrite_guidance = (
                "Write an upgraded_essay calibrated to Band 6.0-6.5 (clear structure, accurate grammar, natural B1-B2 vocabulary that a 4.5-5.5 learner can realistically learn and imitate — avoid overly obscure C2 jargon)."
            )
        else:
            top_b = min(8.5, round_ielts_band(target_band + 1.0))
            rewrite_level = f"Band {top_b:.1f}+"
            rewrite_guidance = (
                f"Write an upgraded_essay (Band {top_b:.1f}+ model rewrite keeping the learner's main ideas where possible)."
            )

        text_prompt = (
            f"Grade this IELTS Writing {task_type} submission strictly according to the official IELTS public band descriptors.\n"
            f"Learner target band: {target_band}. Word count: {word_count}.\n"
            f"PROMPT:\n{prompt_text}\n\n"
            f"ESSAY:\n{essay}\n\n"
            "Instructions:\n"
            "- Score each of the 4 criteria in 0.5 increments (be honest, do not inflate!).\n"
            "- Write all comments, strengths_vi, improvements_vi, and correction explanations in clear, practical Vietnamese.\n"
            "- Provide 4-8 concrete sentence-level corrections (original -> corrected -> explanation_vi).\n"
            f"- {rewrite_guidance}\n"
            "- Provide 5 high-value vocab_suggestions from the topic/rewrite suitable for the learner's target band."
        )

        if chart_bytes and chart_mime:
            payload: Any = [
                {"type": "text", "text": text_prompt},
                {
                    "type": "image",
                    "data": base64.b64encode(chart_bytes).decode("ascii"),
                    "mime_type": chart_mime,
                },
            ]
        else:
            payload = text_prompt

        result = self._create_json(
            payload,
            schema,
            system_instruction="You are a strict, fair, certified IELTS Writing Examiner who explains feedback in Vietnamese.",
        )

        c = result["criteria"]
        for key in ("task_response", "coherence_cohesion", "lexical_resource", "grammatical_range"):
            c[key] = round_ielts_band(c[key])
        result["overall_band"] = round_ielts_band(
            (c["task_response"] + c["coherence_cohesion"] + c["lexical_resource"] + c["grammatical_range"]) / 4.0
        )
        result["word_count"] = word_count
        result["upgraded_target_label"] = rewrite_level
        return result

    # ------------------------------------------------------------------ 5. Speaking Lab

    def generate_speaking_prompt(
        self,
        part: str = "Part 1",
        target_band: float = 6.5,
        topic: str = "",
        with_audio: bool = True,
    ) -> dict[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "part": {"type": "string"},
                "topic": {"type": "string"},
                "examiner_intro": {"type": "string"},
                "questions": {"type": "array", "items": {"type": "string"}},
                "cue_card_bullets": {"type": "array", "items": {"type": "string"}},
                "prep_seconds": {"type": "integer"},
                "speak_seconds": {"type": "integer"},
                "tips_vi": {"type": "array", "items": {"type": "string"}},
                "useful_phrases": {"type": "array", "items": {"type": "string"}},
            },
            "required": [
                "part",
                "topic",
                "examiner_intro",
                "questions",
                "cue_card_bullets",
                "prep_seconds",
                "speak_seconds",
                "tips_vi",
                "useful_phrases",
            ],
        }

        topic_clause = f"Topic: {topic}." if topic.strip() else "Choose a popular real IELTS Speaking topic."
        prompt = (
            f"Create an authentic IELTS Speaking {part} practice prompt for a student aiming for Band {target_band}. {topic_clause}\n"
            "- If Part 1: 3 concise interview questions, prep_seconds=0, speak_seconds=60, cue_card_bullets=[].\n"
            "- If Part 2: 1 Cue Card main prompt in questions[0], 4 cue_card_bullets ('You should say: ...'), prep_seconds=60, speak_seconds=120.\n"
            "- If Part 3: 3 analytical two-way discussion questions, prep_seconds=0, speak_seconds=90, cue_card_bullets=[].\n"
            "- Write tips_vi in Vietnamese and provide 5 natural Band 7.5+ useful_phrases."
        )

        data = self._create_json(
            prompt,
            schema,
            system_instruction="You are a friendly, professional British IELTS Speaking Examiner.",
        )

        if with_audio:
            spoken_prompt = data["examiner_intro"] + " " + " ".join(data["questions"])
            try:
                data["audio_url"] = self.synthesize_single_speaker(spoken_prompt, voice="Kore")
            except Exception as exc:
                data["audio_url"] = None
                data["audio_warning"] = str(exc)
        else:
            data["audio_url"] = None
        return data

    def grade_speaking(
        self,
        part: str,
        prompt_summary: str,
        transcript: str,
        target_band: float = 7.0,
        audio_bytes: bytes | None = None,
        audio_mime: str | None = None,
    ) -> dict[str, Any]:
        schema = {
            "type": "object",
            "properties": {
                "overall_band": {"type": "number"},
                "criteria": {
                    "type": "object",
                    "properties": {
                        "fluency_coherence": {"type": "number"},
                        "lexical_resource": {"type": "number"},
                        "grammatical_range": {"type": "number"},
                        "pronunciation_naturalness": {"type": "number"},
                    },
                    "required": [
                        "fluency_coherence",
                        "lexical_resource",
                        "grammatical_range",
                        "pronunciation_naturalness",
                    ],
                },
                "criteria_comments_vi": {
                    "type": "object",
                    "properties": {
                        "fluency_coherence": {"type": "string"},
                        "lexical_resource": {"type": "string"},
                        "grammatical_range": {"type": "string"},
                        "pronunciation_naturalness": {"type": "string"},
                    },
                    "required": [
                        "fluency_coherence",
                        "lexical_resource",
                        "grammatical_range",
                        "pronunciation_naturalness",
                    ],
                },
                "corrections": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "original": {"type": "string"},
                            "corrected": {"type": "string"},
                            "explanation_vi": {"type": "string"},
                        },
                        "required": ["original", "corrected", "explanation_vi"],
                    },
                },
                "upgraded_answer": {"type": "string"},
                "follow_up_question": {"type": "string"},
                "vocab_suggestions": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "meaning_vi": {"type": "string"},
                            "example": {"type": "string"},
                            "band_level": {"type": "string"},
                        },
                        "required": ["word", "ipa", "meaning_vi", "example", "band_level"],
                    },
                },
            },
            "required": [
                "overall_band",
                "criteria",
                "criteria_comments_vi",
                "corrections",
                "upgraded_answer",
                "follow_up_question",
                "vocab_suggestions",
            ],
        }

        if target_band <= 6.0:
            sp_rewrite_label = "Band 6.0–6.5"
            sp_rewrite_instruction = (
                "Write a natural, achievable Band 6.0-6.5 spoken upgraded_answer (clear everyday connectors, natural conversational phrasing a Band 5.0-5.5 learner can easily shadow without rare idioms)."
            )
        else:
            top_sp = min(8.5, round_ielts_band(target_band + 1.0))
            sp_rewrite_label = f"Band {top_sp:.1f}+"
            sp_rewrite_instruction = (
                f"Write a natural spoken Band {top_sp:.1f} upgraded_answer (conversational, idiomatic, NOT robotic essay English)."
            )

        has_audio = bool(audio_bytes and len(audio_bytes) > 100)
        if has_audio:
            pron_instruction = (
                "- REAL AUDIO ATTACHED: Listen directly to the attached audio recording! Grade pronunciation_naturalness and fluency_coherence from the ACTUAL spoken audio — explicitly point out dropped ending sounds (/s/, /z/, /t/, /d/, /ed/), mispronounced vowels/consonants, word stress errors, long pauses/hesitations, and flat intonation in criteria_comments_vi.pronunciation_naturalness."
            )
        else:
            pron_instruction = (
                "- IMPORTANT HONESTY NOTE on pronunciation_naturalness: You only see the transcribed text (not raw audio). Explicitly mention in criteria_comments_vi.pronunciation_naturalness that this is an estimate from transcript phrasing/word choice, and list 2-3 tricky words from their answer (ending sounds/stress) they should check when replaying their recording."
            )

        prompt = (
            f"Evaluate this IELTS Speaking {part} response strictly by IELTS Speaking band descriptors.\n"
            f"Learner target band: {target_band}.\n"
            f"EXAMINER PROMPT:\n{prompt_summary}\n\n"
            f"CANDIDATE TRANSCRIPT:\n{transcript}\n\n"
            "Instructions:\n"
            "- Score all 4 criteria in 0.5 steps realistically.\n"
            f"{pron_instruction}\n"
            "- Explain strengths and exact fixes in Vietnamese.\n"
            "- Provide concrete corrections (original -> natural/accurate version -> explanation_vi).\n"
            f"- {sp_rewrite_instruction}\n"
            "- Suggest 4-5 high-value spoken vocab_suggestions."
        )

        graded_from_audio = False
        if has_audio and audio_bytes is not None:
            raw_mime = (audio_mime or "audio/webm").split(";")[0].strip().lower()
            mime_map = {
                "audio/mp4": "audio/m4a",
                "audio/x-m4a": "audio/m4a",
                "audio/m4a": "audio/m4a",
                "audio/aac": "audio/aac",
                "audio/webm": "audio/webm",
                "audio/ogg": "audio/ogg",
                "audio/wav": "audio/wav",
                "audio/x-wav": "audio/wav",
                "audio/mpeg": "audio/mp3",
                "audio/mp3": "audio/mp3",
            }
            clean_mime = mime_map.get(raw_mime, "audio/webm")
            audio_payload: Any = [
                {"type": "text", "text": prompt},
                {
                    "type": "audio",
                    "data": base64.b64encode(audio_bytes).decode("ascii"),
                    "mime_type": clean_mime,
                },
            ]
            try:
                result = self._create_json(
                    audio_payload,
                    schema,
                    system_instruction="You are a certified IELTS Speaking Examiner listening directly to a Vietnamese candidate's recording and coaching them in Vietnamese.",
                )
                graded_from_audio = True
            except Exception:
                # Safe fallback to transcript-based evaluation if codec/audio size fails
                result = self._create_json(
                    prompt,
                    schema,
                    system_instruction="You are a certified IELTS Speaking Examiner who coaches Vietnamese learners.",
                )
        else:
            result = self._create_json(
                prompt,
                schema,
                system_instruction="You are a certified IELTS Speaking Examiner who coaches Vietnamese learners.",
            )

        c = result["criteria"]
        for key in ("fluency_coherence", "lexical_resource", "grammatical_range", "pronunciation_naturalness"):
            c[key] = round_ielts_band(c[key])
        result["overall_band"] = round_ielts_band(
            (
                c["fluency_coherence"]
                + c["lexical_resource"]
                + c["grammatical_range"]
                + c["pronunciation_naturalness"]
            )
            / 4.0
        )
        result["transcript"] = transcript
        result["upgraded_target_label"] = sp_rewrite_label
        result["graded_from_audio"] = graded_from_audio
        result["pronunciation_note_vi"] = (
            "🎙️ Đã chấm trực tiếp từ file ghi âm thật: AI đã nghe sóng âm giọng nói của bạn để bắt lỗi âm cuối (/s/, /ed/), trọng âm từ, ngập ngừng và ngữ điệu!"
            if graded_from_audio
            else "ℹ️ Lưu ý minh bạch: Lượt này AI chấm từ bản chữ bạn nhập (không có file ghi âm đính kèm). Hãy bấm 🎙️ Ghi âm trực tiếp qua micro để AI nghe và bắt lỗi phát âm thật nhé!"
        )

        # Synthesize model answer audio so user can shadow-practice!
        try:
            result["upgraded_audio_url"] = self.synthesize_single_speaker(
                result["upgraded_answer"],
                voice="Aoede",
                style="natural clear IELTS candidate speaking smoothly at moderate pace",
            )
        except Exception:
            result["upgraded_audio_url"] = None

        return result

    # ------------------------------------------------------------------ 6. 1-on-1 Tutor Chat

    def chat_tutor(self, message: str, profile: dict[str, Any], reset: bool = False, user_id: int = 1) -> str:
        if reset:
            self._tutor_interactions.pop(user_id, None)
        client = self._get_client()

        sys_instruction = (
            "Bạn là Gia sư IELTS 1-kèm-1 tận tâm, chuyên môn cao (Band 9.0), luôn đồng hành cùng học viên Việt Nam.\n"
            f"Hồ sơ hiện tại của học viên: Tên={profile.get('name', 'Học viên')}, "
            f"Loại thi=IELTS {profile.get('exam_type', 'Academic')}, "
            f"Mục tiêu=Band {profile.get('target_band', 7.0)}, "
            f"Điểm hiện tại: Overall={profile.get('overall_band') or 'Chưa test'}, "
            f"L={profile.get('listening_band') or '-'}, R={profile.get('reading_band') or '-'}, "
            f"W={profile.get('writing_band') or '-'}, S={profile.get('speaking_band') or '-'}.\n"
            "Hãy trả lời bằng tiếng Việt rõ ràng (kèm ví dụ tiếng Anh chuẩn IELTS, IPA khi cần), "
            "giải thích dễ hiểu, trực tiếp vào trọng tâm và khuyến khích người học luyện tập thực tế."
        )

        last_exc: Exception | None = None
        prev_id = self._tutor_interactions.get(user_id)
        for model_name in self._model_candidates():
            kwargs: dict[str, Any] = {
                "model": model_name,
                "input": message,
                "system_instruction": sys_instruction,
            }
            if prev_id and model_name == self._model:
                kwargs["previous_interaction_id"] = prev_id
            try:
                interaction = client.interactions.create(**kwargs)
                self._tutor_interactions[user_id] = interaction.id
                return (interaction.output_text or "").strip()
            except Exception as exc:
                last_exc = exc
                if self._is_rate_limit_or_unavailable(exc):
                    continue
                raise
        assert last_exc is not None
        raise last_exc


    # ------------------------------------------------------------------ 7. Foundation Sentence Translation Check

    def check_translation(self, vi_text: str, user_en: str, sample_en: str = "") -> dict[str, Any]:
        """Grade a Vietnamese -> English practice sentence for Band 5.0-6.0 learners."""
        schema = {
            "type": "object",
            "properties": {
                "score_10": {"type": "number"},
                "is_good": {"type": "boolean"},
                "corrected": {"type": "string"},
                "natural_55": {"type": "string"},
                "feedback_vi": {"type": "string"},
                "grammar_tip_vi": {"type": "string"},
            },
            "required": ["score_10", "is_good", "corrected", "natural_55", "feedback_vi", "grammar_tip_vi"],
        }
        prompt = (
            "You are a friendly Vietnamese IELTS 5.0-6.0 tutor checking a learner's Vietnamese-to-English sentence.\n"
            f"Vietnamese sentence: {vi_text}\n"
            f"Learner's English sentence: {user_en}\n"
            f"Reference sample (Band 5.5): {sample_en}\n\n"
            "Rules:\n"
            "- Keep feedback simple, practical, and calibrated for IELTS 5.0-6.0 (do NOT push unnecessarily fancy C2 words).\n"
            "- score_10: score from 0 to 10 (7.5+ means clear and grammar-accurate enough for Band 5.5+).\n"
            "- corrected: minimally fix the learner's own sentence so it is grammatically accurate.\n"
            "- natural_55: one clean, natural Band 5.5-6.0 version.\n"
            "- feedback_vi & grammar_tip_vi: short, clear Vietnamese explaining exact grammar mistakes (e.g., tense, comma splice, subject-verb agreement, verb pattern)."
        )
        return self._create_json(
            prompt,
            schema,
            system_instruction="You are a patient, practical Vietnamese IELTS foundation teacher.",
        )

    def check_production_drill(
        self,
        task_prompt_vi: str,
        source_en: str,
        user_answer: str,
        sample_en: str = "",
        focus_vi: str = "",
    ) -> dict[str, Any]:
        """Grade a short active Grammar rewrite/fix/combine or Micro-skills writing/speaking drill."""
        schema = {
            "type": "object",
            "properties": {
                "score_10": {"type": "number"},
                "is_good": {"type": "boolean"},
                "corrected": {"type": "string"},
                "natural_55": {"type": "string"},
                "feedback_vi": {"type": "string"},
                "grammar_tip_vi": {"type": "string"},
            },
            "required": ["score_10", "is_good", "corrected", "natural_55", "feedback_vi", "grammar_tip_vi"],
        }
        prompt = (
            "You are a friendly Vietnamese IELTS 5.0-6.0 tutor grading an active sentence/paragraph practice drill.\n"
            f"Task instruction (Vietnamese): {task_prompt_vi}\n"
            f"Source material / original sentence: {source_en or '(None)'}\n"
            f"Lesson focus: {focus_vi or 'IELTS 5.0-5.5 accuracy'}\n"
            f"Reference sample: {sample_en}\n"
            f"Learner's answer:\n{user_answer}\n\n"
            "Rules:\n"
            "- Be practical and encouraging for Band 5.0-6.0 learners.\n"
            "- score_10: 0 to 10 (7.0+ means the learner fulfilled the task accurately).\n"
            "- is_good: true if score_10 >= 7.0.\n"
            "- corrected: fix the learner's own answer with minimal changes.\n"
            "- natural_55: one clean Band 5.5-6.5 model version.\n"
            "- feedback_vi & grammar_tip_vi: concise Vietnamese explaining what worked and the 1-2 most important fixes."
        )
        return self._create_json(
            prompt,
            schema,
            system_instruction="You are a patient, practical Vietnamese IELTS foundation & micro-skills teacher.",
        )
