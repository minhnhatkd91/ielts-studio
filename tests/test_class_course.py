import unittest
from fastapi import HTTPException
from app import class_course as c


class ClassroomTests(unittest.TestCase):
    def place(self, values):
        state=c.fresh()
        for k,v in zip(c.SKILLS,values):
            c.check(state,0,k,0)
            c.apply_score(state,k,{"score":v,"tip":"test"})
        return state

    def test_entry_and_floor(self):
        for points,expected in [([0]*4,1),([45]*4,2),([65]*4,3),([85]*4,4),([100,100,100,20],1)]:
            self.assertEqual(self.place(points)["level"],expected)

    def test_lock_retake_and_graduate(self):
        state=self.place([88]*4)
        with self.assertRaises(HTTPException): c.check(state,4,"writing",0)
        state["lessons"]=list(range(len(c.LEVELS[3][3])))
        for k,v in zip(c.SKILLS,[100,75,50,49]):
            c.check(state,4,k,0)
            c.apply_score(state,k,{"score":v})
        self.assertFalse(state["complete"])
        with self.assertRaises(HTTPException): c.check(state,4,"reading",1)
        with self.assertRaises(HTTPException): c.check(state,4,"speaking",0)
        c.check(state,4,"speaking",1);c.apply_score(state,"speaking",{"score":55})
        self.assertTrue(state["complete"])
        self.assertEqual(state["history"][-1]["average"],70)

    def test_average_and_best_score(self):
        state=self.place([0]*4)
        state["lessons"]=list(range(len(c.LEVELS[0][3])))
        for k in c.SKILLS: c.apply_score(state,k,{"score":60})
        c.check(state,1,"writing",1);c.apply_score(state,"writing",{"score":50})
        self.assertEqual(state["scores"]["writing"]["score"],60)
        c.apply_score(state,"writing",{"score":100})
        self.assertEqual(state["level"],2)
        with self.assertRaises(HTTPException): c.check(state,3,"writing",0)

    def test_papers(self):
        for level in range(5):
            for skill in c.SKILLS:
                ex=c.exercise(5,level,skill,0)
                if skill in ("reading","listening"):
                    self.assertGreaterEqual(len(ex["questions"]),8)
                    self.assertGreaterEqual(len(ex["source"].split()),120)
                    for q in ex["questions"]:
                        self.assertTrue(q["answer"])
                        if q["options"]: self.assertIn(q["answer"],q["options"])
                if level: self.assertNotEqual(ex,c.exercise(5,level,skill,1))
        entry_writing = c.exercise(5, 0, "writing", 0)
        self.assertEqual(entry_writing["title"], "Thói quen cuối tuần của bạn")

    def test_reset_endpoint_clears_progress(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        from fastapi.testclient import TestClient
        from app import database as db
        from app.server import app

        with tempfile.TemporaryDirectory() as directory, patch.object(db, "DB_PATH", Path(directory) / "reset.db"), patch.object(db, "is_postgres", return_value=False):
            db.init_db()
            client = TestClient(app)
            self.assertEqual(client.post("/api/auth/register", json={"username": "resetqa", "password": "1"}).status_code, 200)
            for skill in c.SKILLS:
                ex = client.get(f"/api/classes/0/test/{skill}").json()
                resp = client.post(f"/api/classes/0/test/{skill}", data={"version": ex["version"], "skip": "true"})
                self.assertEqual(resp.status_code, 200)
            placed = client.get("/api/classes").json()["state"]
            self.assertEqual(placed["level"], 1)
            self.assertTrue(placed.get("pending_result"))
            reset = client.post("/api/classes/reset")
            self.assertEqual(reset.status_code, 200)
            self.assertEqual(reset.json(), c.fresh())

    def test_evaluate_product_resilient_scores(self):
        class StubEngine:
            def __init__(self, responses):
                self.responses = list(responses)
                self.calls = 0

            def _create_json(self, data, schema, instruction):
                self.calls += 1
                return self.responses.pop(0)

            def transcribe_audio_bytes(self, audio_bytes, suffix=".webm"):
                return "My name is Nhat and I like studying at home."

        res_float = c.evaluate_product(
            StubEngine([{"task": 12.5, "vocabulary": "15", "grammar": 18.0, "delivery": 14, "tip": "Tốt"}]),
            0, "writing", "Prompt", "Hello", "",
        )
        self.assertEqual(res_float["score"], 59)

        res_100 = c.evaluate_product(
            StubEngine([{"task": 60, "vocabulary": 70, "grammar": 65, "delivery": 65, "tip": "Khá"}]),
            0, "speaking", "Prompt", b"RIFF" + b"\x00" * 200, "audio/webm",
        )
        self.assertEqual(res_100["score"], 65)

        eng_fallback = StubEngine([
            {"task": None, "vocabulary": 10, "grammar": 10, "delivery": 10},
            {"task": 14, "vocabulary": 14, "grammar": 13, "delivery": 15, "tip": "Nói chậm hơn"},
        ])
        res_fb = c.evaluate_product(eng_fallback, 0, "speaking", "Prompt", b"RIFF" + b"\x00" * 200, "audio/webm")
        self.assertEqual(eng_fallback.calls, 2)
        self.assertEqual(res_fb["score"], 56)

