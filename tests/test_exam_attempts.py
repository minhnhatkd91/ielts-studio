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

    def test_seed_signature_skip_and_resync(self):
        from app.seed_bank import SEED_ITEMS

        with tempfile.TemporaryDirectory() as directory, patch.object(db, "DB_PATH", Path(directory) / "test_seed.db"), patch.object(db, "is_postgres", return_value=False):
            db.init_db()
            first = db.seed_bank_if_needed(SEED_ITEMS)
            self.assertEqual(first, len(SEED_ITEMS))
            self.assertEqual(db.seed_bank_if_needed(SEED_ITEMS), 0)
            updated = [dict(SEED_ITEMS[0], payload={**SEED_ITEMS[0]["payload"], "title": "Updated Title"})] + list(SEED_ITEMS[1:])
            db.seed_bank_if_needed(updated)
            row = db.bank_by_seed_keys([SEED_ITEMS[0]["seed_key"]])[SEED_ITEMS[0]["seed_key"]]
            self.assertEqual(row["title"], "Updated Title")

    def test_gemini_location_error_mapped_cleanly(self):
        from fastapi import HTTPException
        from app.server import _handle_gemini_error

        exc = RuntimeError(
            "Error code: 400 - {'error': {'message': 'User location is not supported for the API use.', 'code': 'invalid_request'}}"
        )
        with self.assertRaises(HTTPException) as ctx:
            _handle_gemini_error(exc)
        self.assertEqual(ctx.exception.status_code, 503)
        self.assertIn("US Oregon", str(ctx.exception.detail))

    def test_flexible_password_registration_and_change(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(db, "DB_PATH", Path(directory) / "test_pw.db"), patch.object(db, "is_postgres", return_value=False):
            db.init_db()
            with self.assertRaises(ValueError):
                db.register_user("shortuser", "")
            user = db.register_user("shortuser", "123")
            self.assertIsNotNone(db.authenticate_user("shortuser", "123"))
            db.change_user_password(user["id"], "123", "1")
            self.assertIsNotNone(db.authenticate_user("shortuser", "1"))
            with self.assertRaises(ValueError):
                db.change_user_password(user["id"], "1", "")
