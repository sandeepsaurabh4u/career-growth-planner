import os
import sqlite3
from pathlib import Path

DB_PATH = os.getenv("DATABASE_PATH", "career_planner.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True) if "/" in DB_PATH else None
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target_role TEXT NOT NULL,
            candidate_name TEXT,
            experience_years REAL,
            current_salary REAL,
            currency TEXT DEFAULT 'INR',
            resume_text TEXT,
            result_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
