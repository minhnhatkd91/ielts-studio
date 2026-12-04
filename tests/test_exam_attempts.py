import concurrent.futures
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import database as db


class ExamAttemptTests(unittest.TestCase):
    def test_retries_and_rollback(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(db, "DB_PATH", Path(directory) / "test.db"), patch.object(db, "is_postgres", return_value=False):
            db.init_db()
            item = dict(skill="reading", subtype="test", title="test", prompt_data={},
                        user_answer="1/40", band_score=2, criteria={}, feedback={})
            def save():
                return db.persist_exam_attempt(1, 1, "first", [item], {"reading": 2})
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                results = list(pool.map(lambda _: save(), range(4)))
            self.assertEqual(sum(not r["already_saved"] for r in results), 1)
            self.assertEqual(len(db.get_submissions()), 1)
            self.assertEqual(db.get_xp(1), 25)
            with self.assertRaises(KeyError):
                db.persist_exam_attempt(1, 1, "next", [item, {}], {})
            self.assertEqual(len(db.get_submissions()), 1)
            result = db.persist_exam_attempt(1, 1, "next", [item], {})
            self.assertEqual(result["xp"], 50)
