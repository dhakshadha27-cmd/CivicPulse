"""SQLite storage for CivicPulse inspection records."""

import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path("civicpulse.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS inspections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                damage_type TEXT NOT NULL,
                confidence REAL,
                visual_priority TEXT,
                location_text TEXT,
                latitude REAL,
                longitude REAL,
                notes TEXT
            )
        """)
        conn.commit()

def add_inspection(damage_type, confidence, visual_priority,
                   location_text="", latitude=None, longitude=None, notes=""):
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO inspections
            (created_at, damage_type, confidence, visual_priority,
             location_text, latitude, longitude, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (created_at, damage_type, confidence, visual_priority,
              location_text, latitude, longitude, notes))
        conn.commit()
        return cursor.lastrowid

def get_inspections():
    with get_connection() as conn:
        return conn.execute("""
            SELECT id, created_at, damage_type, confidence, visual_priority,
                   location_text, latitude, longitude, notes
            FROM inspections
            ORDER BY id DESC
        """).fetchall()
