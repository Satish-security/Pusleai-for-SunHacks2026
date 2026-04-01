import sqlite3
from datetime import datetime

DB_PATH = "pulseai.db"

def init_db():
    """Create tables if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS moods (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            mood      TEXT NOT NULL,
            emoji     TEXT,
            note      TEXT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            role      TEXT NOT NULL,
            message   TEXT NOT NULL,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_mood(mood: str, emoji: str = "", note: str = ""):
    """Save a mood entry to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO moods (mood, emoji, note, timestamp) VALUES (?, ?, ?, ?)",
        (mood, emoji, note, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def get_moods(limit: int = 50):
    """Retrieve recent mood entries."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT mood, emoji, note, timestamp FROM moods ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [{"mood": r[0], "emoji": r[1], "note": r[2], "timestamp": r[3]} for r in rows]

def save_chat(role: str, message: str):
    """Save a chat message to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chats (role, message, timestamp) VALUES (?, ?, ?)",
        (role, message, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
