"""SQLite 저장소 — 별도 DB 설치 없이 backend/data/gift.db 에 저장합니다."""
import json
import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.getenv("DB_PATH") or os.path.join(os.path.dirname(__file__), "data", "gift.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS favorites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    item TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (user_id, name)
);
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    criteria TEXT NOT NULL,
    items TEXT NOT NULL,
    source TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with connect() as db:
        db.executescript(SCHEMA)


# --- users ---
def get_user(username):
    with connect() as db:
        row = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        return dict(row) if row else None


def create_user(username, password_hash):
    with connect() as db:
        cur = db.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        return cur.lastrowid


# --- favorites ---
def list_favorites(user_id):
    with connect() as db:
        rows = db.execute(
            "SELECT id, item, created_at FROM favorites WHERE user_id = ? ORDER BY id DESC", (user_id,)
        ).fetchall()
        return [{"id": r["id"], "createdAt": r["created_at"], **json.loads(r["item"])} for r in rows]


def add_favorite(user_id, item):
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO favorites (user_id, name, item) VALUES (?, ?, ?)",
            (user_id, item["name"], json.dumps(item, ensure_ascii=False)),
        )
        row = db.execute("SELECT id FROM favorites WHERE user_id = ? AND name = ?", (user_id, item["name"])).fetchone()
        return row["id"]


def remove_favorite(user_id, fav_id):
    with connect() as db:
        return db.execute("DELETE FROM favorites WHERE id = ? AND user_id = ?", (fav_id, user_id)).rowcount > 0


# --- history ---
def add_history(user_id, criteria, items, source):
    with connect() as db:
        cur = db.execute(
            "INSERT INTO history (user_id, criteria, items, source) VALUES (?, ?, ?, ?)",
            (user_id, json.dumps(criteria, ensure_ascii=False), json.dumps(items, ensure_ascii=False), source),
        )
        # 사용자당 최근 30건만 보관
        db.execute(
            "DELETE FROM history WHERE user_id = ? AND id NOT IN "
            "(SELECT id FROM history WHERE user_id = ? ORDER BY id DESC LIMIT 30)",
            (user_id, user_id),
        )
        return cur.lastrowid


def _history_row(r):
    return {
        "id": r["id"],
        "createdAt": r["created_at"],
        "criteria": json.loads(r["criteria"]),
        "items": json.loads(r["items"]),
        "source": r["source"],
    }


def list_history(user_id):
    with connect() as db:
        rows = db.execute("SELECT * FROM history WHERE user_id = ? ORDER BY id DESC", (user_id,)).fetchall()
        return [_history_row(r) for r in rows]


def remove_history(user_id, history_id):
    with connect() as db:
        return db.execute("DELETE FROM history WHERE id = ? AND user_id = ?", (history_id, user_id)).rowcount > 0
