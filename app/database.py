"""SQLite persistence layer for multi-user IELTS Studio (profiles, scores, XP, SRS vocab, and shared Question Bank)."""

from __future__ import annotations

import contextlib
import datetime
import hashlib
import hmac
import json
import queue
import re
import secrets
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Iterator

from app.config import (
    AUDIO_DIR,
    DB_PATH,
    get_admin_password,
    get_admin_username,
    get_database_url,
    get_session_secret_env,
    round_ielts_band,
)

USERNAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,23}$")
PBKDF2_ITERATIONS = 200_000
_PG_SERIAL_TABLES = ("users", "submissions", "vocab_items", "exercise_bank")


def is_postgres() -> bool:
    url = get_database_url()
    return url.startswith("postgresql://")


class _DualRow(dict):
    """Dict row that also supports integer indexing (row[0]) just like sqlite3.Row."""

    def __getitem__(self, key: Any) -> Any:
        if isinstance(key, int):
            return list(self.values())[key]
        return super().__getitem__(key)


def _translate_sql_for_pg(sql: str) -> tuple[str, bool]:
    """Translate lightweight SQLite queries into PostgreSQL-compatible SQL."""
    s = sql.strip()
    if s.upper().startswith("INSERT OR IGNORE INTO "):
        s = "INSERT INTO " + s[len("INSERT OR IGNORE INTO ") :]
        if "ON CONFLICT" not in s.upper():
            s = s.rstrip(";") + " ON CONFLICT DO NOTHING"
    s = s.replace("?", "%s")
    needs_returning = False
    m = re.match(r"INSERT\s+INTO\s+([a-zA-Z_][a-zA-Z0-9_]*)\b", s, flags=re.IGNORECASE)
    if m and m.group(1).lower() in _PG_SERIAL_TABLES and "RETURNING" not in s.upper():
        s = s.rstrip(";") + " RETURNING id"
        needs_returning = True
    return s, needs_returning


class _PgCompatCursor:
    def __init__(self, pg_cur: Any, lastrowid: int | None = None) -> None:
        self._cur = pg_cur
        self.lastrowid = lastrowid
        self.rowcount = pg_cur.rowcount

    def fetchone(self) -> Any:
        row = self._cur.fetchone()
        return _DualRow(row) if isinstance(row, dict) else row

    def fetchall(self) -> list[Any]:
        rows = self._cur.fetchall()
        return [_DualRow(r) if isinstance(r, dict) else r for r in rows]


class _PgCompatConn:
    """Thin PostgreSQL adapter matching the subset of sqlite3.Connection used in this module."""

    def __init__(self, raw_conn: Any) -> None:
        self._conn = raw_conn

    def execute(self, sql: str, params: Any = ()) -> _PgCompatCursor:
        pg_sql, needs_returning = _translate_sql_for_pg(sql)
        cur = self._conn.cursor()
        if params:
            cur.execute(pg_sql, tuple(params))
        else:
            cur.execute(pg_sql)
        last_id: int | None = None
        if needs_returning:
            row = cur.fetchone()
            if row:
                last_id = int(row["id"] if isinstance(row, dict) else row[0])
        return _PgCompatCursor(cur, lastrowid=last_id)

    def commit(self) -> None:
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()


_PG_POOL_LOCK = threading.Lock()
_PG_POOL: queue.LifoQueue[tuple[Any, float]] = queue.LifoQueue(maxsize=6)
_PG_POOL_URL = ""
_VOCAB_SCHEMA_VERIFIED: set[tuple[bool, str]] = set()


def _pg_discard(raw: Any) -> None:
    try:
        raw.close()
    except Exception:
        pass


def _pg_acquire(url: str) -> Any:
    global _PG_POOL_URL
    with _PG_POOL_LOCK:
        if _PG_POOL_URL != url:
            while True:
                try:
                    old_raw, _ = _PG_POOL.get_nowait()
                    _pg_discard(old_raw)
                except queue.Empty:
                    break
            _PG_POOL_URL = url

    now = time.monotonic()
    while True:
        try:
            raw, last_used = _PG_POOL.get_nowait()
        except queue.Empty:
            break
        if getattr(raw, "closed", True) or getattr(raw, "broken", False) or (now - last_used) > 240:
            _pg_discard(raw)
            continue
        if (now - last_used) > 30:
            try:
                raw.execute("SELECT 1")
                raw.rollback()
            except Exception:
                _pg_discard(raw)
                continue
        return raw

    import psycopg
    from psycopg.rows import dict_row

    return psycopg.connect(url, row_factory=dict_row, connect_timeout=15)


@contextlib.contextmanager
def _connect() -> Iterator[Any]:
    if is_postgres():
        url = get_database_url()
        raw = _pg_acquire(url)
        conn = _PgCompatConn(raw)
        try:
            yield conn
        except Exception:
            try:
                raw.rollback()
            except Exception:
                pass
            if getattr(raw, "closed", True) or getattr(raw, "broken", False):
                _pg_discard(raw)
            else:
                try:
                    _PG_POOL.put_nowait((raw, time.monotonic()))
                except queue.Full:
                    _pg_discard(raw)
            raise
        else:
            try:
                if not getattr(raw, "closed", True) and not getattr(raw, "broken", False):
                    raw.rollback()
                    _PG_POOL.put_nowait((raw, time.monotonic()))
                else:
                    _pg_discard(raw)
            except Exception:
                _pg_discard(raw)
        return

    conn = sqlite3.connect(str(DB_PATH), timeout=15.0)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def _get_table_columns(conn: Any, table_name: str) -> set[str]:
    if is_postgres():
        rows = conn.execute(
            "SELECT column_name FROM information_schema.columns WHERE table_schema = 'public' AND table_name = ?",
            (table_name,),
        ).fetchall()
        return {str(r["column_name"]) for r in rows}
    rows = conn.execute(f"PRAGMA table_info({table_name})").fetchall()
    return {str(r["name"]) for r in rows}


# ------------------------------------------------------------------ Password & Session Secret Helpers


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("ascii"), PBKDF2_ITERATIONS).hex()
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        scheme, iter_str, salt, expected = stored_hash.split("$", 3)
        if scheme != "pbkdf2_sha256":
            return False
        iters = int(iter_str)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("ascii"), iters).hex()
        return hmac.compare_digest(actual, expected)
    except Exception:
        return False


def get_or_create_session_secret() -> str:
    env_secret = get_session_secret_env()
    if env_secret:
        return env_secret
    existing = _kv_get("session_secret", "")
    if existing:
        return existing
    generated = secrets.token_hex(32)
    _kv_set("session_secret", generated)
    return generated


# ------------------------------------------------------------------ Schema & Auto-Migration


def _now_str() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def _init_postgres_schema(conn: _PgCompatConn) -> None:
    existing_tables = {
        str(r["table_name"])
        for r in conn.execute(
            "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"
        ).fetchall()
    }
    required_tables = {"users", "submissions", "vocab_items", "exercise_bank", "app_kv", "user_kv", "ai_usage"}
    if required_tables.issubset(existing_tables):
        return
    statements = [
        """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            is_admin INTEGER NOT NULL DEFAULT 0,
            name TEXT NOT NULL DEFAULT 'Học viên IELTS',
            exam_type TEXT NOT NULL DEFAULT 'Academic',
            target_band DOUBLE PRECISION NOT NULL DEFAULT 5.5,
            placement_completed INTEGER NOT NULL DEFAULT 0,
            overall_band DOUBLE PRECISION,
            listening_band DOUBLE PRECISION,
            reading_band DOUBLE PRECISION,
            writing_band DOUBLE PRECISION,
            speaking_band DOUBLE PRECISION,
            diagnosis_summary TEXT NOT NULL DEFAULT '',
            roadmap_json TEXT NOT NULL DEFAULT '[]',
            streak_days INTEGER NOT NULL DEFAULT 0,
            last_active_date TEXT,
            created_at TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS submissions (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL DEFAULT 1,
            skill TEXT NOT NULL,
            subtype TEXT NOT NULL DEFAULT '',
            title TEXT NOT NULL,
            prompt_json TEXT NOT NULL DEFAULT '{}',
            user_answer TEXT NOT NULL DEFAULT '',
            band_score DOUBLE PRECISION NOT NULL,
            criteria_json TEXT NOT NULL DEFAULT '{}',
            feedback_json TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS vocab_items (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL DEFAULT 1,
            word TEXT NOT NULL,
            ipa TEXT NOT NULL DEFAULT '',
            meaning_vi TEXT NOT NULL DEFAULT '',
            example TEXT NOT NULL DEFAULT '',
            band_level TEXT NOT NULL DEFAULT '5.5',
            source_skill TEXT NOT NULL DEFAULT 'General',
            mastered INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            pos_vi TEXT NOT NULL DEFAULT 'COLLOCATION',
            usage_vi TEXT NOT NULL DEFAULT '',
            examples_json TEXT NOT NULL DEFAULT '[]',
            interval_days INTEGER NOT NULL DEFAULT 0,
            repetitions INTEGER NOT NULL DEFAULT 0,
            next_review_at TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS exercise_bank (
            id SERIAL PRIMARY KEY,
            skill TEXT NOT NULL,
            subtype TEXT NOT NULL DEFAULT '',
            title TEXT NOT NULL DEFAULT '',
            topic TEXT NOT NULL DEFAULT '',
            payload_json TEXT NOT NULL,
            source TEXT NOT NULL DEFAULT 'ai',
            seed_key TEXT,
            times_served INTEGER NOT NULL DEFAULT 0,
            last_served_at TEXT,
            created_at TEXT NOT NULL
        )
        """,
        "CREATE INDEX IF NOT EXISTS idx_bank_bucket ON exercise_bank (skill, subtype, times_served)",
        "CREATE INDEX IF NOT EXISTS idx_submissions_user ON submissions (user_id, id)",
        "CREATE INDEX IF NOT EXISTS idx_vocab_user ON vocab_items (user_id, mastered, id)",
        "CREATE TABLE IF NOT EXISTS app_kv (key TEXT PRIMARY KEY, value TEXT NOT NULL)",
        "CREATE TABLE IF NOT EXISTS user_kv (user_id INTEGER NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL, PRIMARY KEY (user_id, key))",
        "CREATE TABLE IF NOT EXISTS ai_usage (user_id INTEGER NOT NULL, usage_date TEXT NOT NULL, count INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (user_id, usage_date))",
    ]
    for stmt in statements:
        conn.execute(stmt)


def init_db() -> None:
    """Create tables (PostgreSQL when DATABASE_URL is set, otherwise SQLite) and migrate seamlessly."""
    pg = is_postgres()
    with _connect() as conn:
        if pg:
            _init_postgres_schema(conn)
        else:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("PRAGMA busy_timeout=10000")
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS user_profile (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    name TEXT NOT NULL DEFAULT 'Học viên IELTS',
                    exam_type TEXT NOT NULL DEFAULT 'Academic',
                    target_band REAL NOT NULL DEFAULT 5.5,
                    placement_completed INTEGER NOT NULL DEFAULT 0,
                    overall_band REAL,
                    listening_band REAL,
                    reading_band REAL,
                    writing_band REAL,
                    speaking_band REAL,
                    diagnosis_summary TEXT NOT NULL DEFAULT '',
                    roadmap_json TEXT NOT NULL DEFAULT '[]',
                    streak_days INTEGER NOT NULL DEFAULT 0,
                    last_active_date TEXT
                );

                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    is_admin INTEGER NOT NULL DEFAULT 0,
                    name TEXT NOT NULL DEFAULT 'Học viên IELTS',
                    exam_type TEXT NOT NULL DEFAULT 'Academic',
                    target_band REAL NOT NULL DEFAULT 5.5,
                    placement_completed INTEGER NOT NULL DEFAULT 0,
                    overall_band REAL,
                    listening_band REAL,
                    reading_band REAL,
                    writing_band REAL,
                    speaking_band REAL,
                    diagnosis_summary TEXT NOT NULL DEFAULT '',
                    roadmap_json TEXT NOT NULL DEFAULT '[]',
                    streak_days INTEGER NOT NULL DEFAULT 0,
                    last_active_date TEXT,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS submissions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL DEFAULT 1,
                    skill TEXT NOT NULL,
                    subtype TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL,
                    prompt_json TEXT NOT NULL DEFAULT '{}',
                    user_answer TEXT NOT NULL DEFAULT '',
                    band_score REAL NOT NULL,
                    criteria_json TEXT NOT NULL DEFAULT '{}',
                    feedback_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS vocab_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL DEFAULT 1,
                    word TEXT NOT NULL,
                    ipa TEXT NOT NULL DEFAULT '',
                    meaning_vi TEXT NOT NULL DEFAULT '',
                    example TEXT NOT NULL DEFAULT '',
                    band_level TEXT NOT NULL DEFAULT '5.5',
                    source_skill TEXT NOT NULL DEFAULT 'General',
                    mastered INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL,
                    pos_vi TEXT NOT NULL DEFAULT 'COLLOCATION',
                    usage_vi TEXT NOT NULL DEFAULT '',
                    examples_json TEXT NOT NULL DEFAULT '[]',
                    interval_days INTEGER NOT NULL DEFAULT 0,
                    repetitions INTEGER NOT NULL DEFAULT 0,
                    next_review_at TEXT
                );

                CREATE TABLE IF NOT EXISTS exercise_bank (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    skill TEXT NOT NULL,
                    subtype TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL DEFAULT '',
                    topic TEXT NOT NULL DEFAULT '',
                    payload_json TEXT NOT NULL,
                    source TEXT NOT NULL DEFAULT 'ai',
                    seed_key TEXT,
                    times_served INTEGER NOT NULL DEFAULT 0,
                    last_served_at TEXT,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_bank_bucket ON exercise_bank (skill, subtype, times_served);

                CREATE TABLE IF NOT EXISTS app_kv (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS user_kv (
                    user_id INTEGER NOT NULL,
                    key TEXT NOT NULL,
                    value TEXT NOT NULL,
                    PRIMARY KEY (user_id, key)
                );

                CREATE TABLE IF NOT EXISTS ai_usage (
                    user_id INTEGER NOT NULL,
                    usage_date TEXT NOT NULL,
                    count INTEGER NOT NULL DEFAULT 0,
                    PRIMARY KEY (user_id, usage_date)
                );
                """
            )

        # Ensure columns on older databases
        if pg:
            col_rows = conn.execute(
                "SELECT table_name, column_name FROM information_schema.columns "
                "WHERE table_schema = 'public' AND table_name IN ('submissions', 'vocab_items')"
            ).fetchall()
            sub_cols = {str(r["column_name"]) for r in col_rows if r["table_name"] == "submissions"}
            voc_cols = {str(r["column_name"]) for r in col_rows if r["table_name"] == "vocab_items"}
        else:
            sub_cols = _get_table_columns(conn, "submissions")
            voc_cols = _get_table_columns(conn, "vocab_items")
        if "user_id" not in sub_cols:
            conn.execute("ALTER TABLE submissions ADD COLUMN user_id INTEGER NOT NULL DEFAULT 1")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_submissions_user ON submissions (user_id, id)")

        added_voc_col = False
        if "user_id" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN user_id INTEGER NOT NULL DEFAULT 1")
            added_voc_col = True
        if "pos_vi" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN pos_vi TEXT NOT NULL DEFAULT 'COLLOCATION'")
        if "usage_vi" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN usage_vi TEXT NOT NULL DEFAULT ''")
        if "examples_json" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN examples_json TEXT NOT NULL DEFAULT '[]'")
        if "interval_days" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN interval_days INTEGER NOT NULL DEFAULT 0")
        if "repetitions" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN repetitions INTEGER NOT NULL DEFAULT 0")
        if "next_review_at" not in voc_cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN next_review_at TEXT")
        if not pg or added_voc_col:
            conn.execute("CREATE INDEX IF NOT EXISTS idx_vocab_user ON vocab_items (user_id, mastered, id)")
        _VOCAB_SCHEMA_VERIFIED.add((pg, "pg" if pg else str(DB_PATH)))

        # Migrate legacy single-user row into users(id=1) if users is empty
        user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        admin_username = get_admin_username()
        admin_pw_env = get_admin_password()
        if user_count == 0:
            legacy = None if pg else conn.execute("SELECT * FROM user_profile WHERE id = 1").fetchone()
            pw_hash = hash_password(admin_pw_env or secrets.token_urlsafe(24))
            now = _now_str()
            if legacy:
                conn.execute(
                    """
                    INSERT INTO users (
                        id, username, password_hash, is_admin, name, exam_type, target_band,
                        placement_completed, overall_band, listening_band, reading_band,
                        writing_band, speaking_band, diagnosis_summary, roadmap_json,
                        streak_days, last_active_date, created_at
                    ) VALUES (1, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        admin_username,
                        pw_hash,
                        legacy["name"],
                        legacy["exam_type"],
                        legacy["target_band"],
                        legacy["placement_completed"],
                        legacy["overall_band"],
                        legacy["listening_band"],
                        legacy["reading_band"],
                        legacy["writing_band"],
                        legacy["speaking_band"],
                        legacy["diagnosis_summary"],
                        legacy["roadmap_json"],
                        legacy["streak_days"],
                        legacy["last_active_date"],
                        now,
                    ),
                )
            else:
                conn.execute(
                    """
                    INSERT INTO users (id, username, password_hash, is_admin, name, exam_type, target_band, created_at)
                    VALUES (1, ?, ?, 1, 'Chủ sở hữu IELTS Studio', 'Academic', 5.5, ?)
                    """,
                    (admin_username, pw_hash, now),
                )
            if pg:
                conn.execute(
                    "SELECT setval(pg_get_serial_sequence('users', 'id'), COALESCE((SELECT MAX(id) FROM users), 1), true)"
                )

            # Copy legacy personal app_kv keys to user_kv(user_id=1)
            for pkey in ("user_xp", "active_dates", "lesson_stars", "card_memory", "study_notes", "foundation_done"):
                row = conn.execute("SELECT value FROM app_kv WHERE key = ?", (pkey,)).fetchone()
                if row:
                    conn.execute(
                        "INSERT OR IGNORE INTO user_kv (user_id, key, value) VALUES (1, ?, ?)",
                        (pkey, row["value"]),
                    )
        elif admin_pw_env:
            # Sync Cloud ADMIN_PASSWORD env var so owner can always sign in as Admin
            existing_admin = conn.execute(
                "SELECT id FROM users WHERE LOWER(username) = LOWER(?)",
                (admin_username,),
            ).fetchone()
            pw_hash = hash_password(admin_pw_env)
            if existing_admin:
                conn.execute(
                    "UPDATE users SET password_hash = ?, is_admin = 1 WHERE id = ?",
                    (pw_hash, existing_admin["id"]),
                )
            else:
                conn.execute(
                    """
                    INSERT INTO users (username, password_hash, is_admin, name, exam_type, target_band, created_at)
                    VALUES (?, ?, 1, 'Admin IELTS Studio', 'Academic', 5.5, ?)
                    """,
                    (admin_username, pw_hash, _now_str()),
                )

        conn.commit()


# ------------------------------------------------------------------ Multi-User Auth & Profile Helpers


def _sanitize_user_row(row: sqlite3.Row | None) -> dict[str, Any] | None:
    if not row:
        return None
    data = dict(row)
    data.pop("password_hash", None)
    try:
        data["roadmap"] = json.loads(data.pop("roadmap_json", "[]") or "[]")
    except json.JSONDecodeError:
        data["roadmap"] = []
    data["placement_completed"] = bool(data.get("placement_completed"))
    data["is_admin"] = bool(data.get("is_admin"))
    return data


def get_user_by_id(user_id: int) -> dict[str, Any] | None:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (int(user_id),)).fetchone()
    return _sanitize_user_row(row)


def count_users() -> int:
    with _connect() as conn:
        return int(conn.execute("SELECT COUNT(*) FROM users").fetchone()[0])


def register_user(
    username: str,
    password: str,
    display_name: str = "",
    exam_type: str = "Academic",
    target_band: float = 5.5,
    default_roadmap: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    uname = (username or "").strip().lower()
    if not USERNAME_RE.match(uname):
        raise ValueError("Tên đăng nhập phải dài 3–24 ký tự, bắt đầu bằng chữ/số và chỉ gồm a-z, 0-9, ., _, -.")
    if len(password or "") < 6:
        raise ValueError("Mật khẩu cần ít nhất 6 ký tự.")
    name = (display_name or "").strip() or uname
    exam = exam_type if exam_type in ("Academic", "General Training") else "Academic"
    band = round_ielts_band(target_band)
    pw_hash = hash_password(password)
    roadmap_json = json.dumps(default_roadmap or [], ensure_ascii=False)
    now = _now_str()

    with _connect() as conn:
        exists = conn.execute("SELECT id FROM users WHERE LOWER(username) = LOWER(?)", (uname,)).fetchone()
        if exists:
            raise ValueError("Tên đăng nhập này đã có người dùng. Hãy chọn tên khác nhé.")
        cur = conn.execute(
            """
            INSERT INTO users (username, password_hash, is_admin, name, exam_type, target_band, roadmap_json, created_at)
            VALUES (?, ?, 0, ?, ?, ?, ?, ?)
            """,
            (uname, pw_hash, name[:60], exam, band, roadmap_json, now),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM users WHERE id = ?", (cur.lastrowid,)).fetchone()
    user = _sanitize_user_row(row)
    assert user is not None
    return user


def authenticate_user(username: str, password: str) -> dict[str, Any] | None:
    uname = (username or "").strip().lower()
    if not uname or not password:
        return None
    with _connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE LOWER(username) = LOWER(?)", (uname,)).fetchone()
    if not row:
        return None
    if not verify_password(password, str(row["password_hash"] or "")):
        return None
    return _sanitize_user_row(row)


def change_user_password(user_id: int, current_password: str, new_password: str) -> None:
    if len(new_password or "") < 6:
        raise ValueError("Mật khẩu mới cần ít nhất 6 ký tự.")
    with _connect() as conn:
        row = conn.execute("SELECT password_hash FROM users WHERE id = ?", (user_id,)).fetchone()
        if not row:
            raise ValueError("Không tìm thấy tài khoản.")
        if current_password and not verify_password(current_password, str(row["password_hash"] or "")):
            raise ValueError("Mật khẩu hiện tại chưa đúng.")
        conn.execute("UPDATE users SET password_hash = ? WHERE id = ?", (hash_password(new_password), user_id))
        conn.commit()


# ------------------------------------------------------------------ Per-User AI Daily Quota


def get_ai_usage_today(user_id: int) -> int:
    today = datetime.date.today().isoformat()
    with _connect() as conn:
        row = conn.execute(
            "SELECT count FROM ai_usage WHERE user_id = ? AND usage_date = ?",
            (user_id, today),
        ).fetchone()
    return int(row["count"]) if row else 0


def consume_ai_quota(user_id: int, is_admin: bool, daily_limit: int) -> tuple[bool, int, int]:
    """Check and increment per-user daily AI calls. Admin is never limited."""
    today = datetime.date.today().isoformat()
    with _connect() as conn:
        row = conn.execute(
            "SELECT count FROM ai_usage WHERE user_id = ? AND usage_date = ?",
            (user_id, today),
        ).fetchone()
        used = int(row["count"]) if row else 0
        if not is_admin and used >= daily_limit:
            return False, used, daily_limit
        new_count = used + 1
        conn.execute(
            """
            INSERT INTO ai_usage (user_id, usage_date, count) VALUES (?, ?, ?)
            ON CONFLICT(user_id, usage_date) DO UPDATE SET count = excluded.count
            """,
            (user_id, today, new_count),
        )
        conn.commit()
    return True, new_count, daily_limit


# ------------------------------------------------------------------ Profile, Roadmap & Submissions (User-Scoped)


def _touch_streak(conn: sqlite3.Connection, user_id: int = 1) -> None:
    today = datetime.date.today()
    today_str = today.isoformat()
    row = conn.execute(
        "SELECT streak_days, last_active_date FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()
    if not row:
        return
    last_date_str = row["last_active_date"]
    streak = int(row["streak_days"] or 0)
    if last_date_str == today_str:
        return
    if last_date_str:
        try:
            last_date = datetime.date.fromisoformat(last_date_str)
            delta = (today - last_date).days
            streak = streak + 1 if delta == 1 else 1
        except ValueError:
            streak = 1
    else:
        streak = 1
    conn.execute(
        "UPDATE users SET streak_days = ?, last_active_date = ? WHERE id = ?",
        (streak, today_str, user_id),
    )


def get_profile(user_id: int = 1) -> dict[str, Any]:
    return get_user_by_id(user_id) or {}


def update_profile_settings(
    name: str | None = None,
    exam_type: str | None = None,
    target_band: float | None = None,
    user_id: int = 1,
) -> dict[str, Any]:
    with _connect() as conn:
        fields: list[str] = []
        values: list[Any] = []
        if name is not None and name.strip():
            fields.append("name = ?")
            values.append(name.strip()[:60])
        if exam_type in ("Academic", "General Training"):
            fields.append("exam_type = ?")
            values.append(exam_type)
        if target_band is not None:
            fields.append("target_band = ?")
            values.append(round_ielts_band(target_band))
        if fields:
            values.append(user_id)
            conn.execute(f"UPDATE users SET {', '.join(fields)} WHERE id = ?", values)
            conn.commit()
    return get_profile(user_id)


def save_placement_result(
    listening: float,
    reading: float,
    writing: float,
    speaking: float,
    summary: str,
    roadmap: list[dict[str, Any]],
    full_report: dict[str, Any],
    user_id: int = 1,
) -> dict[str, Any]:
    l_b = round_ielts_band(listening)
    r_b = round_ielts_band(reading)
    w_b = round_ielts_band(writing)
    s_b = round_ielts_band(speaking)
    overall = round_ielts_band((l_b + r_b + w_b + s_b) / 4.0)
    now = _now_str()

    normalized_roadmap = []
    for idx, week in enumerate(roadmap, start=1):
        tasks = []
        for t_idx, task in enumerate(week.get("tasks", [])):
            if isinstance(task, str):
                tasks.append({"id": f"w{idx}_t{t_idx}", "text": task, "done": False})
            elif isinstance(task, dict):
                tasks.append({
                    "id": task.get("id") or f"w{idx}_t{t_idx}",
                    "text": task.get("text", ""),
                    "done": bool(task.get("done", False)),
                })
        normalized_roadmap.append({
            "week": week.get("week", f"Tuần {idx}"),
            "focus": week.get("focus", ""),
            "tasks": tasks,
        })

    with _connect() as conn:
        _touch_streak(conn, user_id)
        conn.execute(
            """
            UPDATE users
            SET placement_completed = 1,
                overall_band = ?,
                listening_band = ?,
                reading_band = ?,
                writing_band = ?,
                speaking_band = ?,
                diagnosis_summary = ?,
                roadmap_json = ?
            WHERE id = ?
            """,
            (
                overall,
                l_b,
                r_b,
                w_b,
                s_b,
                summary,
                json.dumps(normalized_roadmap, ensure_ascii=False),
                user_id,
            ),
        )
        conn.execute(
            """
            INSERT INTO submissions (user_id, skill, subtype, title, prompt_json, user_answer, band_score, criteria_json, feedback_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                "placement",
                "4-skill",
                "Bài Kiểm tra Trình độ Đầu vào (4 Kỹ năng)",
                "{}",
                "Diagnostic Placement Test",
                overall,
                json.dumps({"Listening": l_b, "Reading": r_b, "Writing": w_b, "Speaking": s_b}, ensure_ascii=False),
                json.dumps(full_report, ensure_ascii=False),
                now,
            ),
        )
        conn.commit()
    return get_profile(user_id)


def toggle_roadmap_task(task_id: str, done: bool, user_id: int = 1) -> list[dict[str, Any]]:
    profile = get_profile(user_id)
    roadmap = profile.get("roadmap", [])
    for week in roadmap:
        for task in week.get("tasks", []):
            if task.get("id") == task_id:
                task["done"] = bool(done)
    with _connect() as conn:
        _touch_streak(conn, user_id)
        conn.execute(
            "UPDATE users SET roadmap_json = ? WHERE id = ?",
            (json.dumps(roadmap, ensure_ascii=False), user_id),
        )
        conn.commit()
    return roadmap


def record_submission(
    skill: str,
    subtype: str,
    title: str,
    prompt_data: dict[str, Any],
    user_answer: str,
    band_score: float,
    criteria: dict[str, Any],
    feedback: dict[str, Any],
    user_id: int = 1,
    *, connection: Any = None,
) -> int:
    """Save a graded exercise for user_id and update that user's rolling bands."""
    rounded = round_ielts_band(band_score)
    now = _now_str()

    with (_connect() if connection is None else contextlib.nullcontext(connection)) as conn:
        _touch_streak(conn, user_id)
        cur = conn.execute(
            """
            INSERT INTO submissions (user_id, skill, subtype, title, prompt_json, user_answer, band_score, criteria_json, feedback_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                skill,
                subtype,
                title,
                json.dumps(prompt_data, ensure_ascii=False),
                user_answer,
                rounded,
                json.dumps(criteria, ensure_ascii=False),
                json.dumps(feedback, ensure_ascii=False),
                now,
            ),
        )
        sub_id = int(cur.lastrowid)

        col_map = {
            "listening": "listening_band",
            "reading": "reading_band",
            "writing": "writing_band",
            "speaking": "speaking_band",
        }
        col = col_map.get(skill.lower())
        if col:
            recent_rows = conn.execute(
                "SELECT band_score FROM submissions WHERE user_id = ? AND skill = ? ORDER BY id DESC LIMIT 3",
                (user_id, skill.lower()),
            ).fetchall()
            recent_avg = sum(float(r["band_score"]) for r in recent_rows) / len(recent_rows)
            new_skill_band = round_ielts_band(recent_avg)
            conn.execute(f"UPDATE users SET {col} = ? WHERE id = ?", (new_skill_band, user_id))

            prof = conn.execute(
                "SELECT listening_band, reading_band, writing_band, speaking_band FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()
            available = [
                float(prof[c])
                for c in ("listening_band", "reading_band", "writing_band", "speaking_band")
                if prof and prof[c] is not None
            ]
            if available:
                overall = round_ielts_band(sum(available) / len(available))
                conn.execute("UPDATE users SET overall_band = ? WHERE id = ?", (overall, user_id))
        if connection is None:
            conn.commit()
    return sub_id



def persist_exam_attempt(user_id, number, attempt, submissions, bands):
    key = f"practice_exam:{number}:{attempt}"
    with _connect() as conn:
        claimed = conn.execute(
            "INSERT INTO user_kv (user_id,key,value) VALUES (?,?,?) "
            "ON CONFLICT(user_id,key) DO NOTHING", (user_id, key, "{}"))
        if claimed.rowcount == 0:
            row = conn.execute("SELECT value FROM user_kv WHERE user_id=? AND key=?",
                               (user_id, key)).fetchone()
            return {**json.loads(row["value"]), "already_saved": True}
        ids = {item["skill"]: record_submission(**item, user_id=user_id, connection=conn)
               for item in submissions}
        conn.execute("INSERT INTO user_kv (user_id,key,value) VALUES (?,'user_xp','25') "
                     "ON CONFLICT(user_id,key) DO UPDATE SET value = "
                     "CAST(CAST(user_kv.value AS INTEGER) + 25 AS TEXT)", (user_id,))
        xp = conn.execute("SELECT value FROM user_kv WHERE user_id=? AND key='user_xp'",
                          (user_id,)).fetchone()
        today = datetime.date.today().isoformat()
        row = conn.execute("SELECT value FROM user_kv WHERE user_id=? AND key='active_dates'",
                           (user_id,)).fetchone()
        dates = json.loads(row["value"]) if row else []
        if today not in dates:
            conn.execute("INSERT INTO user_kv (user_id,key,value) VALUES (?,'active_dates',?) "
                         "ON CONFLICT(user_id,key) DO UPDATE SET value=excluded.value",
                         (user_id, json.dumps((dates + [today])[-60:])))
        result = {"ok": True, "saved_ids": ids, "bands": bands, "xp": int(xp["value"])}
        conn.execute("UPDATE user_kv SET value=? WHERE user_id=? AND key=?",
                     (json.dumps(result), user_id, key))
        conn.commit()
        return {**result, "already_saved": False}


def get_submissions(skill: str | None = None, limit: int = 40, user_id: int = 1) -> list[dict[str, Any]]:
    with _connect() as conn:
        if skill and skill != "all":
            rows = conn.execute(
                "SELECT * FROM submissions WHERE user_id = ? AND skill = ? ORDER BY id DESC LIMIT ?",
                (user_id, skill, limit),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM submissions WHERE user_id = ? ORDER BY id DESC LIMIT ?",
                (user_id, limit),
            ).fetchall()

    items: list[dict[str, Any]] = []
    for r in rows:
        d = dict(r)
        d["criteria"] = json.loads(d.pop("criteria_json", "{}") or "{}")
        d["feedback"] = json.loads(d.pop("feedback_json", "{}") or "{}")
        d["prompt"] = json.loads(d.pop("prompt_json", "{}") or "{}")
        items.append(d)
    return items


def get_submission_by_id(sub_id: int, user_id: int = 1) -> dict[str, Any] | None:
    with _connect() as conn:
        row = conn.execute(
            "SELECT * FROM submissions WHERE id = ? AND user_id = ?",
            (sub_id, user_id),
        ).fetchone()
    if not row:
        return None
    d = dict(row)
    d["criteria"] = json.loads(d.pop("criteria_json", "{}") or "{}")
    d["feedback"] = json.loads(d.pop("feedback_json", "{}") or "{}")
    d["prompt"] = json.loads(d.pop("prompt_json", "{}") or "{}")
    return d


def get_dashboard_data(user_id: int = 1) -> dict[str, Any]:
    profile = get_profile(user_id)
    with _connect() as conn:
        total_exercises = conn.execute("SELECT COUNT(*) FROM submissions WHERE user_id = ?", (user_id,)).fetchone()[0]
        vocab_total = conn.execute("SELECT COUNT(*) FROM vocab_items WHERE user_id = ?", (user_id,)).fetchone()[0]
        vocab_mastered = conn.execute(
            "SELECT COUNT(*) FROM vocab_items WHERE user_id = ? AND mastered = 1",
            (user_id,),
        ).fetchone()[0]
        today_iso = datetime.date.today().isoformat()
        vocab_due = conn.execute(
            "SELECT COUNT(*) FROM vocab_items WHERE user_id = ? AND (next_review_at IS NULL OR next_review_at = '' OR next_review_at <= ?)",
            (user_id, today_iso),
        ).fetchone()[0]
        skill_counts_rows = conn.execute(
            "SELECT skill, COUNT(*) as cnt, AVG(band_score) as avg_band FROM submissions WHERE user_id = ? GROUP BY skill",
            (user_id,),
        ).fetchall()
        progress_rows = conn.execute(
            "SELECT id, skill, band_score, created_at, title FROM submissions WHERE user_id = ? ORDER BY id ASC LIMIT 30",
            (user_id,),
        ).fetchall()

    skill_stats = {
        r["skill"]: {"count": r["cnt"], "avg_band": round_ielts_band(r["avg_band"])}
        for r in skill_counts_rows
    }
    progress_series = [dict(r) for r in progress_rows]
    recent = get_submissions(limit=8, user_id=user_id)

    return {
        "profile": profile,
        "stats": {
            "total_exercises": total_exercises,
            "vocab_total": vocab_total,
            "vocab_mastered": vocab_mastered,
            "vocab_due": vocab_due,
            "by_skill": skill_stats,
        },
        "progress_series": progress_series,
        "recent_submissions": recent,
    }


def list_vocab(user_id: int = 1) -> list[dict[str, Any]]:
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM vocab_items WHERE user_id = ? ORDER BY mastered ASC, id DESC",
            (user_id,),
        ).fetchall()
    return [{**dict(r), "mastered": bool(r["mastered"])} for r in rows]


def add_vocab(
    word: str,
    ipa: str = "",
    meaning_vi: str = "",
    example: str = "",
    band_level: str = "5.5",
    source_skill: str = "General",
    user_id: int = 1,
) -> dict[str, Any]:
    return add_rich_vocab(
        word=word,
        ipa=ipa,
        meaning_vi=meaning_vi,
        example=example,
        band_level=band_level,
        source_skill=source_skill,
        user_id=user_id,
    )


_SRS_INTERVALS = (1, 3, 7, 14, 30)


def _format_vocab_row(row: sqlite3.Row) -> dict[str, Any]:
    today_iso = datetime.date.today().isoformat()
    d = dict(row)
    d["mastered"] = bool(d.get("mastered"))
    d["interval_days"] = int(d.get("interval_days") or 0)
    d["repetitions"] = int(d.get("repetitions") or 0)
    next_rev = d.get("next_review_at") or ""
    d["next_review_at"] = next_rev or today_iso
    d["is_due"] = (not next_rev) or (next_rev <= today_iso)
    try:
        d["examples"] = json.loads(d.pop("examples_json", "[]") or "[]")
    except Exception:
        d["examples"] = []
    return d


def review_vocab_srs(vocab_id: int, remembered: bool, user_id: int = 1) -> dict[str, Any] | None:
    """Real SM-2 lite spaced repetition schedule: 1 -> 3 -> 7 -> 14 -> 30 days."""
    _ensure_vocab_extra_columns()
    today = datetime.date.today()
    today_iso = today.isoformat()
    with _connect() as conn:
        row = conn.execute(
            "SELECT * FROM vocab_items WHERE id = ? AND user_id = ?",
            (vocab_id, user_id),
        ).fetchone()
        if not row:
            return None
        prev_reps = int(row["repetitions"] or 0)
        if remembered:
            new_reps = prev_reps + 1
            interval = _SRS_INTERVALS[min(new_reps - 1, len(_SRS_INTERVALS) - 1)]
            next_due = (today + datetime.timedelta(days=interval)).isoformat()
            mastered_flag = 1 if interval >= 14 else 0
        else:
            new_reps = 0
            interval = 0
            next_due = today_iso
            mastered_flag = 0

        conn.execute(
            """
            UPDATE vocab_items
            SET repetitions = ?, interval_days = ?, next_review_at = ?, mastered = ?
            WHERE id = ? AND user_id = ?
            """,
            (new_reps, interval, next_due, mastered_flag, vocab_id, user_id),
        )
        conn.commit()
        updated = conn.execute("SELECT * FROM vocab_items WHERE id = ?", (vocab_id,)).fetchone()
    if remembered:
        add_xp(10, user_id=user_id)
    else:
        _record_today_active(user_id)
    return _format_vocab_row(updated) if updated else None


def toggle_vocab_mastered(vocab_id: int, mastered: bool, user_id: int = 1) -> bool:
    _ensure_vocab_extra_columns()
    today = datetime.date.today()
    if mastered:
        interval = 14
        reps = 4
        next_due = (today + datetime.timedelta(days=interval)).isoformat()
    else:
        interval = 0
        reps = 0
        next_due = today.isoformat()
    with _connect() as conn:
        cur = conn.execute(
            """
            UPDATE vocab_items
            SET mastered = ?, interval_days = ?, repetitions = ?, next_review_at = ?
            WHERE id = ? AND user_id = ?
            """,
            (1 if mastered else 0, interval, reps, next_due, vocab_id, user_id),
        )
        conn.commit()
        return cur.rowcount > 0


def delete_vocab(vocab_id: int, user_id: int = 1) -> bool:
    with _connect() as conn:
        cur = conn.execute("DELETE FROM vocab_items WHERE id = ? AND user_id = ?", (vocab_id, user_id))
        conn.commit()
        return cur.rowcount > 0


# ------------------------------------------------------------------ Exercise Bank (Shared Read + Admin/AI Pool)

_TRANSIENT_KEYS = (
    "bank_id",
    "bank_source",
    "audio_pending",
    "times_served",
    "bank_skill",
    "bank_subtype",
)


def clean_payload(payload: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in payload.items() if k not in _TRANSIENT_KEYS}


def audio_file_exists(url: str | None) -> bool:
    if not url:
        return False
    return (AUDIO_DIR / Path(str(url)).name).exists()


def payload_has_audio(skill: str, payload: dict[str, Any]) -> bool:
    if skill in ("listening", "speaking"):
        return audio_file_exists(payload.get("audio_url"))
    if skill == "placement":
        return audio_file_exists((payload.get("listening") or {}).get("audio_url")) and audio_file_exists(
            (payload.get("speaking") or {}).get("audio_url")
        )
    return True


def derive_bank_meta(skill: str, subtype: str, payload: dict[str, Any]) -> tuple[str, str]:
    if skill == "placement":
        title = f"Test đầu vào — {(payload.get('listening') or {}).get('title', 'IELTS 4 kỹ năng')}"
        topic = str((payload.get("speaking") or {}).get("topic", ""))
    elif skill == "speaking":
        topic = str(payload.get("topic", ""))
        title = f"{payload.get('part', subtype)}: {topic}".strip()
    elif skill == "writing":
        title = str(payload.get("title") or f"Writing {subtype}")
        topic = str(payload.get("prompt", ""))[:180]
    else:
        title = str(payload.get("title") or f"{skill.title()} {subtype}")
        topic = title
    return title[:200], topic[:200]


def _kv_get(key: str, default: str) -> str:
    with _connect() as conn:
        row = conn.execute("SELECT value FROM app_kv WHERE key = ?", (key,)).fetchone()
    return str(row["value"]) if row else default


def _kv_set(key: str, value: str) -> None:
    with _connect() as conn:
        conn.execute(
            "INSERT INTO app_kv (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, value),
        )
        conn.commit()


def _user_kv_get(user_id: int, key: str, default: str) -> str:
    with _connect() as conn:
        row = conn.execute(
            "SELECT value FROM user_kv WHERE user_id = ? AND key = ?",
            (user_id, key),
        ).fetchone()
    return str(row["value"]) if row else default


def _user_kv_set(user_id: int, key: str, value: str) -> None:
    with _connect() as conn:
        conn.execute(
            "INSERT INTO user_kv (user_id, key, value) VALUES (?, ?, ?) "
            "ON CONFLICT(user_id, key) DO UPDATE SET value = excluded.value",
            (user_id, key, value),
        )
        conn.commit()


def get_prefetch_enabled() -> bool:
    return _kv_get("prefetch_enabled", "0") == "1"


def get_prefetch_target() -> int:
    try:
        return max(1, min(3, int(_kv_get("prefetch_target", "1"))))
    except ValueError:
        return 1


def set_prefetch_settings(enabled: bool | None = None, target: int | None = None) -> None:
    if enabled is not None:
        _kv_set("prefetch_enabled", "1" if enabled else "0")
    if target is not None:
        _kv_set("prefetch_target", str(max(1, min(3, int(target)))))


def bank_add(
    skill: str,
    subtype: str,
    payload: dict[str, Any],
    source: str = "ai",
    served: bool = False,
    seed_key: str | None = None,
) -> int:
    clean = clean_payload(payload)
    title, topic = derive_bank_meta(skill, subtype, clean)
    now = _now_str()
    with _connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO exercise_bank
                (skill, subtype, title, topic, payload_json, source, seed_key, times_served, last_served_at, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                skill,
                subtype,
                title,
                topic,
                json.dumps(clean, ensure_ascii=False),
                source,
                seed_key,
                1 if served else 0,
                now if served else None,
                now,
            ),
        )
        conn.commit()
        return int(cur.lastrowid)


def _row_to_item(row: sqlite3.Row, include_payload: bool = True) -> dict[str, Any]:
    d = dict(row)
    raw = d.pop("payload_json", "{}")
    if include_payload:
        d["payload"] = json.loads(raw or "{}")
    return d


def bank_get(bank_id: int, mark_served: bool = False) -> dict[str, Any] | None:
    with _connect() as conn:
        row = conn.execute("SELECT * FROM exercise_bank WHERE id = ?", (bank_id,)).fetchone()
        if not row:
            return None
        if mark_served:
            conn.execute(
                "UPDATE exercise_bank SET times_served = times_served + 1, last_served_at = ? WHERE id = ?",
                (_now_str(), bank_id),
            )
            conn.commit()
    item = _row_to_item(row)
    if mark_served:
        item["times_served"] = int(item["times_served"]) + 1
    return item


def bank_update_payload(bank_id: int, payload: dict[str, Any]) -> None:
    with _connect() as conn:
        conn.execute(
            "UPDATE exercise_bank SET payload_json = ? WHERE id = ?",
            (json.dumps(clean_payload(payload), ensure_ascii=False), bank_id),
        )
        conn.commit()


def bank_by_seed_keys(seed_keys: list[str]) -> dict[str, dict[str, Any]]:
    """Lookup seeded exercise_bank rows by seed_key cleanly across SQLite/PostgreSQL."""
    want = {str(k) for k in seed_keys if k}
    if not want:
        return {}
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM exercise_bank WHERE seed_key IS NOT NULL"
        ).fetchall()
    out: dict[str, dict[str, Any]] = {}
    for row in rows:
        sk = row["seed_key"]
        if sk in want:
            out[str(sk)] = _row_to_item(row)
    return out


def bank_pick(
    skill: str,
    subtype: str = "",
    topic: str = "",
    unserved_only: bool = True,
    allow_any_subtype: bool = False,
) -> dict[str, Any] | None:
    clauses = ["skill = ?"]
    params: list[Any] = [skill]
    if subtype:
        clauses.append("subtype = ?")
        params.append(subtype)
    if topic.strip():
        like = f"%{topic.strip().lower()}%"
        clauses.append("(LOWER(title) LIKE ? OR LOWER(topic) LIKE ?)")
        params.extend([like, like])
    if unserved_only:
        clauses.append("times_served = 0")

    sql = (
        f"SELECT * FROM exercise_bank WHERE {' AND '.join(clauses)} "
        "ORDER BY times_served ASC, RANDOM() LIMIT 25"
    )
    with _connect() as conn:
        rows = conn.execute(sql, params).fetchall()

    if not rows:
        if allow_any_subtype and subtype:
            return bank_pick(skill, "", topic=topic, unserved_only=unserved_only)
        return None

    min_served = rows[0]["times_served"]
    candidates = [r for r in rows if r["times_served"] == min_served]
    ready = [r for r in candidates if payload_has_audio(skill, json.loads(r["payload_json"] or "{}"))]
    chosen = (ready or candidates)[0]
    return bank_get(int(chosen["id"]), mark_served=True)


def bank_count_unserved(skill: str, subtype: str) -> int:
    with _connect() as conn:
        row = conn.execute(
            "SELECT COUNT(*) FROM exercise_bank WHERE skill = ? AND subtype = ? AND times_served = 0",
            (skill, subtype),
        ).fetchone()
    return int(row[0])


def bank_list_unserved(skills: tuple[str, ...]) -> list[dict[str, Any]]:
    placeholders = ",".join("?" for _ in skills)
    order = "CASE skill WHEN 'placement' THEN 0 WHEN 'listening' THEN 1 WHEN 'speaking' THEN 2 ELSE 3 END"
    with _connect() as conn:
        rows = conn.execute(
            f"SELECT * FROM exercise_bank WHERE times_served = 0 AND skill IN ({placeholders}) "
            f"ORDER BY {order}, id ASC",
            skills,
        ).fetchall()
    return [_row_to_item(r) for r in rows]


def bank_list(skill: str = "all", limit: int = 300) -> list[dict[str, Any]]:
    cols = "id, skill, subtype, title, topic, source, seed_key, times_served, last_served_at, created_at, payload_json"
    order = (
        "CASE skill WHEN 'placement' THEN 0 WHEN 'listening' THEN 1 WHEN 'reading' THEN 2 "
        "WHEN 'writing' THEN 3 ELSE 4 END, subtype, times_served ASC, id DESC"
    )
    with _connect() as conn:
        if skill and skill != "all":
            rows = conn.execute(
                f"SELECT {cols} FROM exercise_bank WHERE skill = ? ORDER BY {order} LIMIT ?",
                (skill, limit),
            ).fetchall()
        else:
            rows = conn.execute(
                f"SELECT {cols} FROM exercise_bank ORDER BY {order} LIMIT ?",
                (limit,),
            ).fetchall()
    items: list[dict[str, Any]] = []
    for r in rows:
        d = dict(r)
        d["new_formats"] = (d.pop("seed_key", "") or "").startswith("skills-")
        raw_p = d.pop("payload_json", "{}")
        try:
            p = json.loads(raw_p or "{}")
        except Exception:
            p = {}
        d["level"] = p.get("level") or ("Level 1" if d["skill"] in ("reading", "listening") else "")
        d["level_label"] = p.get("level_label") or ""
        if d["skill"] == "reading":
            d["word_count"] = int(p.get("word_count") or len((p.get("passage") or "").split()))
            d["question_count"] = len(p.get("questions") or [])
        elif d["skill"] == "listening":
            d["question_count"] = len(p.get("questions") or [])
        items.append(d)
    return items


def bank_stats() -> dict[str, Any]:
    with _connect() as conn:
        rows = conn.execute(
            """
            SELECT skill, subtype, COUNT(*) AS total,
                   SUM(CASE WHEN times_served = 0 THEN 1 ELSE 0 END) AS unserved
            FROM exercise_bank
            GROUP BY skill, subtype
            ORDER BY skill, subtype
            """
        ).fetchall()
    buckets = [
        {"skill": r["skill"], "subtype": r["subtype"], "total": int(r["total"]), "unserved": int(r["unserved"] or 0)}
        for r in rows
    ]
    by_skill: dict[str, dict[str, int]] = {}
    for b in buckets:
        s = by_skill.setdefault(b["skill"], {"total": 0, "unserved": 0})
        s["total"] += b["total"]
        s["unserved"] += b["unserved"]
    return {
        "total": sum(b["total"] for b in buckets),
        "unserved": sum(b["unserved"] for b in buckets),
        "by_skill": by_skill,
        "buckets": buckets,
    }


def seed_bank_if_needed(seed_items: list[dict[str, Any]]) -> int:
    sig_parts = []
    prepared: list[tuple[dict[str, Any], dict[str, Any], str, str, str]] = []
    for item in seed_items:
        clean = clean_payload(item["payload"])
        title, topic = derive_bank_meta(item["skill"], item["subtype"], clean)
        new_json = json.dumps(clean, ensure_ascii=False)
        sig_parts.append(
            f"{item['seed_key']}|{item['skill']}|{item['subtype']}|{title}|{clean.get('level','')}|{clean.get('word_count','')}"
        )
        prepared.append((item, clean, title, topic, new_json))
    expected_sig = hashlib.sha256("\n".join(sig_parts).encode("utf-8")).hexdigest()[:24]

    with _connect() as conn:
        sig_row = conn.execute("SELECT value FROM app_kv WHERE key = 'seed_bank_sig'").fetchone()
        cnt_row = conn.execute("SELECT COUNT(*) FROM exercise_bank WHERE seed_key IS NOT NULL").fetchone()
        existing_sig = sig_row["value"] if sig_row else ""
        seeded_count = int(cnt_row[0]) if cnt_row else 0
        if existing_sig == expected_sig and seeded_count >= len(seed_items):
            return 0

        existing = {
            r["seed_key"]: (int(r["id"]), r["title"], r["payload_json"])
            for r in conn.execute(
                "SELECT id, seed_key, title, payload_json FROM exercise_bank WHERE seed_key IS NOT NULL"
            ).fetchall()
        }
        added = 0
        now = _now_str()
        for item, clean, title, topic, new_json in prepared:
            key = item["seed_key"]
            if key in existing:
                row_id, old_title, old_json = existing[key]
                if old_title != title:
                    conn.execute(
                        """
                        UPDATE exercise_bank
                        SET skill = ?, subtype = ?, title = ?, topic = ?, payload_json = ?,
                            times_served = 0, last_served_at = NULL
                        WHERE id = ?
                        """,
                        (item["skill"], item["subtype"], title, topic, new_json, row_id),
                    )
                else:
                    try:
                        old_obj = json.loads(old_json or "{}")
                    except Exception:
                        old_obj = {}
                    if old_obj.get("level") != clean.get("level") or old_obj.get("word_count") != clean.get("word_count"):
                        merged = dict(clean)
                        if old_obj.get("audio_url"):
                            merged["audio_url"] = old_obj["audio_url"]
                        conn.execute(
                            "UPDATE exercise_bank SET payload_json = ? WHERE id = ?",
                            (json.dumps(merged, ensure_ascii=False), row_id),
                        )
                continue
            conn.execute(
                """
                INSERT INTO exercise_bank
                    (skill, subtype, title, topic, payload_json, source, seed_key, times_served, last_served_at, created_at)
                VALUES (?, ?, ?, ?, ?, 'seed', ?, 0, NULL, ?)
                """,
                (item["skill"], item["subtype"], title, topic, new_json, key, now),
            )
            added += 1
        conn.execute(
            "INSERT INTO app_kv (key, value) VALUES ('seed_bank_sig', ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (expected_sig,),
        )
        conn.commit()
    return added


# ------------------------------------------------------------------ Foundation Progress & Roadmap 5.0-5.5


def get_foundation_done(user_id: int = 1) -> list[str]:
    raw = _user_kv_get(user_id, "foundation_done", "[]")
    try:
        data = json.loads(raw)
        return [str(x) for x in data] if isinstance(data, list) else []
    except Exception:
        return []


def mark_foundation_done(item_id: str, done: bool = True, user_id: int = 1) -> list[str]:
    current = set(get_foundation_done(user_id))
    if done:
        current.add(item_id)
    else:
        current.discard(item_id)
    ordered = sorted(current)
    _user_kv_set(user_id, "foundation_done", json.dumps(ordered, ensure_ascii=False))
    with _connect() as conn:
        _touch_streak(conn, user_id)
        conn.commit()
    return ordered


def set_user_roadmap_preset(roadmap: list[dict[str, Any]], summary: str, user_id: int = 1) -> dict[str, Any]:
    with _connect() as conn:
        _touch_streak(conn, user_id)
        conn.execute(
            "UPDATE users SET diagnosis_summary = ?, roadmap_json = ? WHERE id = ?",
            (summary, json.dumps(roadmap, ensure_ascii=False), user_id),
        )
        conn.commit()
    return get_profile(user_id)


def apply_roadmap_55_if_empty(roadmap_default: list[dict[str, Any]], user_id: int = 1) -> None:
    profile = get_profile(user_id)
    if not profile or profile.get("roadmap"):
        return
    summary = (
        "Lộ trình Chắc nền 10 tuần (từ 3.5–4.0 → IELTS 5.0–5.5+): Học đều ~30 phút/ngày qua 26 bài Ngữ pháp (A1–B2), "
        "340 thẻ từ vựng theo 19 chủ đề, luyện phát âm và tăng dần độ dài bài nghe, đọc."
    )
    with _connect() as conn:
        conn.execute(
            """
            UPDATE users
            SET target_band = 5.5,
                diagnosis_summary = ?,
                roadmap_json = ?
            WHERE id = ?
            """,
            (summary, json.dumps(roadmap_default, ensure_ascii=False), user_id),
        )
        conn.commit()


# ------------------------------------------------------------------ Studio XP, 6-Stage Growth, Weekly Strip, Stars & Notes

GROWTH_STAGES: list[dict[str, Any]] = [
    {"code": "01", "name": "Hạt giống", "min_xp": 0, "next_xp": 100, "desc": "Bắt đầu gieo nền tảng ngữ pháp & từ vựng mỗi ngày"},
    {"code": "02", "name": "Nảy mầm", "min_xp": 100, "next_xp": 260, "desc": "Nắm chắc các loại câu cơ bản và cụm từ đầu tiên"},
    {"code": "03", "name": "Phát triển thân", "min_xp": 260, "next_xp": 500, "desc": "Vá sạch lỗi viết câu và phản xạ nghe hiểu Part 1–2"},
    {"code": "04", "name": "Phân cành", "min_xp": 500, "next_xp": 850, "desc": "Đủ vốn nền bước vào luyện đề 4 kỹ năng IELTS 5.0+"},
    {"code": "05", "name": "Ra lá", "min_xp": 850, "next_xp": 1300, "desc": "Ổn định kỹ thuật làm bài, chạm vững Band 5.5"},
    {"code": "06", "name": "Kết trái", "min_xp": 1300, "next_xp": 2000, "desc": "Sẵn sàng tự tin thi thật vượt mốc IELTS 5.5–6.0+"},
]


def _ensure_vocab_extra_columns() -> None:
    pg = is_postgres()
    cache_key = (pg, "pg" if pg else str(DB_PATH))
    if cache_key in _VOCAB_SCHEMA_VERIFIED:
        return
    with _connect() as conn:
        cols = _get_table_columns(conn, "vocab_items")
        if "user_id" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN user_id INTEGER NOT NULL DEFAULT 1")
        if "pos_vi" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN pos_vi TEXT NOT NULL DEFAULT 'COLLOCATION'")
        if "usage_vi" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN usage_vi TEXT NOT NULL DEFAULT ''")
        if "examples_json" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN examples_json TEXT NOT NULL DEFAULT '[]'")
        if "interval_days" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN interval_days INTEGER NOT NULL DEFAULT 0")
        if "repetitions" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN repetitions INTEGER NOT NULL DEFAULT 0")
        if "next_review_at" not in cols:
            conn.execute("ALTER TABLE vocab_items ADD COLUMN next_review_at TEXT")
        conn.commit()
    _VOCAB_SCHEMA_VERIFIED.add(cache_key)


def _record_today_active(user_id: int = 1) -> list[str]:
    today_str = datetime.date.today().isoformat()
    try:
        dates = json.loads(_user_kv_get(user_id, "active_dates", "[]"))
        if not isinstance(dates, list):
            dates = []
    except Exception:
        dates = []
    if today_str not in dates:
        dates.append(today_str)
        dates = dates[-60:]
        _user_kv_set(user_id, "active_dates", json.dumps(dates))
    with _connect() as conn:
        _touch_streak(conn, user_id)
        conn.commit()
    return dates


def get_weekly_activity(user_id: int = 1) -> list[dict[str, Any]]:
    try:
        active = set(json.loads(_user_kv_get(user_id, "active_dates", "[]")))
    except Exception:
        active = set()
    today = datetime.date.today()
    monday = today - datetime.timedelta(days=today.weekday())
    labels = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
    out: list[dict[str, Any]] = []
    for idx, label in enumerate(labels):
        d = monday + datetime.timedelta(days=idx)
        iso = d.isoformat()
        out.append({"label": label, "date": iso, "active": iso in active, "is_today": d == today})
    return out


def get_xp(user_id: int = 1) -> int:
    try:
        return max(0, int(_user_kv_get(user_id, "user_xp", "0")))
    except ValueError:
        return 0


def add_xp(points: int, user_id: int = 1) -> int:
    if points <= 0:
        return get_xp(user_id)
    total = get_xp(user_id) + int(points)
    _user_kv_set(user_id, "user_xp", str(total))
    _record_today_active(user_id)
    return total


def get_growth_status(user_id: int = 1) -> dict[str, Any]:
    xp = get_xp(user_id)
    current = GROWTH_STAGES[0]
    next_stage = GROWTH_STAGES[1]
    for i, st in enumerate(GROWTH_STAGES):
        if xp >= st["min_xp"]:
            current = st
            next_stage = GROWTH_STAGES[i + 1] if i + 1 < len(GROWTH_STAGES) else st
    span = max(1, current["next_xp"] - current["min_xp"])
    pct = 100 if current == next_stage else min(100, round(((xp - current["min_xp"]) / span) * 100))
    return {"xp": xp, "current": current, "next": next_stage, "percent": pct, "stages": GROWTH_STAGES}


def get_lesson_stars(user_id: int = 1) -> dict[str, int]:
    try:
        data = json.loads(_user_kv_get(user_id, "lesson_stars", "{}"))
        return {str(k): int(v) for k, v in data.items()} if isinstance(data, dict) else {}
    except Exception:
        return {}


def set_lesson_stars(lesson_id: str, stars: int, xp_reward: int = 20, user_id: int = 1) -> dict[str, int]:
    stars_map = get_lesson_stars(user_id)
    prev = stars_map.get(lesson_id, 0)
    clamped = max(0, min(3, int(stars)))
    if clamped > prev:
        stars_map[lesson_id] = clamped
        _user_kv_set(user_id, "lesson_stars", json.dumps(stars_map, ensure_ascii=False))
        add_xp(xp_reward * (clamped - prev), user_id=user_id)
    else:
        add_xp(5, user_id=user_id)
    return stars_map


def get_card_memory(user_id: int = 1) -> dict[str, str]:
    try:
        data = json.loads(_user_kv_get(user_id, "card_memory", "{}"))
        return {str(k): str(v) for k, v in data.items()} if isinstance(data, dict) else {}
    except Exception:
        return {}


def set_card_memory(card_id: str, status: str, user_id: int = 1) -> dict[str, str]:
    mem = get_card_memory(user_id)
    if status in ("remembered", "need_review"):
        prev = mem.get(card_id)
        mem[card_id] = status
        _user_kv_set(user_id, "card_memory", json.dumps(mem, ensure_ascii=False))
        if status == "remembered" and prev != "remembered":
            add_xp(10, user_id=user_id)
        else:
            _record_today_active(user_id)
    return mem


def get_grammar_checklists(user_id: int = 1) -> dict[str, list[int]]:
    try:
        data = json.loads(_user_kv_get(user_id, "grammar_checklists", "{}"))
        if not isinstance(data, dict):
            return {}
        return {str(k): [int(i) for i in v if isinstance(i, int)] for k, v in data.items() if isinstance(v, list)}
    except Exception:
        return {}


def toggle_grammar_checklist(lesson_id: str, index: int, checked: bool, user_id: int = 1) -> dict[str, list[int]]:
    data = get_grammar_checklists(user_id)
    cur = set(data.get(lesson_id, []))
    if checked:
        cur.add(int(index))
    else:
        cur.discard(int(index))
    data[lesson_id] = sorted(cur)
    _user_kv_set(user_id, "grammar_checklists", json.dumps(data, ensure_ascii=False))
    _record_today_active(user_id)
    return data


def get_study_notes(user_id: int = 1) -> str:
    return _user_kv_get(user_id, "study_notes", "")


def save_study_notes(text: str, user_id: int = 1) -> str:
    _user_kv_set(user_id, "study_notes", text)
    return text


def add_rich_vocab(
    word: str,
    ipa: str = "",
    meaning_vi: str = "",
    example: str = "",
    band_level: str = "5.5",
    source_skill: str = "Lộ trình",
    pos_vi: str = "COLLOCATION",
    usage_vi: str = "",
    examples: list[dict[str, str]] | None = None,
    user_id: int = 1,
) -> dict[str, Any]:
    _ensure_vocab_extra_columns()
    now = _now_str()
    today_iso = datetime.date.today().isoformat()
    cleaned = word.strip()
    ex_json = json.dumps(examples or [], ensure_ascii=False)
    with _connect() as conn:
        existing = conn.execute(
            "SELECT * FROM vocab_items WHERE user_id = ? AND LOWER(word) = LOWER(?)",
            (user_id, cleaned),
        ).fetchone()
        if existing:
            conn.execute(
                """
                UPDATE vocab_items
                SET ipa = CASE WHEN ? != '' THEN ? ELSE ipa END,
                    meaning_vi = CASE WHEN ? != '' THEN ? ELSE meaning_vi END,
                    pos_vi = CASE WHEN ? != '' THEN ? ELSE pos_vi END,
                    usage_vi = CASE WHEN ? != '' THEN ? ELSE usage_vi END,
                    examples_json = CASE WHEN ? != '[]' THEN ? ELSE examples_json END,
                    mastered = 0,
                    next_review_at = ?
                WHERE id = ? AND user_id = ?
                """,
                (ipa, ipa, meaning_vi, meaning_vi, pos_vi, pos_vi, usage_vi, usage_vi, ex_json, ex_json, today_iso, existing["id"], user_id),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM vocab_items WHERE id = ?", (existing["id"],)).fetchone()
        else:
            cur = conn.execute(
                """
                INSERT INTO vocab_items
                    (user_id, word, ipa, meaning_vi, example, band_level, source_skill, mastered, created_at, pos_vi, usage_vi, examples_json, interval_days, repetitions, next_review_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?, ?, 0, 0, ?)
                """,
                (user_id, cleaned, ipa.strip(), meaning_vi.strip(), example.strip(), band_level, source_skill, now, pos_vi, usage_vi, ex_json, today_iso),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM vocab_items WHERE id = ?", (cur.lastrowid,)).fetchone()
    return _format_vocab_row(row)


def list_rich_vocab(user_id: int = 1) -> list[dict[str, Any]]:
    _ensure_vocab_extra_columns()
    today_iso = datetime.date.today().isoformat()
    with _connect() as conn:
        rows = conn.execute(
            """
            SELECT * FROM vocab_items
            WHERE user_id = ?
            ORDER BY
                CASE WHEN next_review_at IS NULL OR next_review_at = '' OR next_review_at <= ? THEN 0 ELSE 1 END,
                mastered ASC,
                next_review_at ASC,
                id DESC
            """,
            (user_id, today_iso),
        ).fetchall()
    return [_format_vocab_row(r) for r in rows]
