from typing import Optional
from datetime import datetime
import os
import sqlite3
import json
import logging

class Database:
    def __init__(self, db_path: str = "bot_storage.db"):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize SQLite database with required tables"""
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS keys (
                    user_id INTEGER,
                    key_type TEXT,
                    algorithm TEXT,
                    key_data BLOB,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (user_id, key_type, algorithm)
                );

                CREATE TABLE IF NOT EXISTS messages (
                    message_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender_id INTEGER,
                    recipient_id INTEGER,
                    algorithm TEXT,
                    ciphertext BLOB,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

    def store_key(self, user_id: int, key_type: str, algorithm: str, 
                  key_data: bytes, metadata: dict = None):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO keys (user_id, key_type, algorithm, key_data, metadata) "
                "VALUES (?, ?, ?, ?, ?)",
                (user_id, key_type, algorithm, key_data, 
                 json.dumps(metadata) if metadata else None)
            )

    def get_key(self, user_id: int, key_type: str, algorithm: str) -> Optional[tuple]:
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT key_data, metadata FROM keys "
                "WHERE user_id = ? AND key_type = ? AND algorithm = ?",
                (user_id, key_type, algorithm)
            ).fetchone()
            if row:
                return row[0], json.loads(row[1]) if row[1] else {}
        return None

    def store_message(self, sender_id: int, recipient_id: int,
                     algorithm: str, ciphertext: bytes, metadata: dict = None) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO messages (sender_id, recipient_id, algorithm, ciphertext, metadata) "
                "VALUES (?, ?, ?, ?, ?)",
                (sender_id, recipient_id, algorithm, ciphertext,
                 json.dumps(metadata) if metadata else None)
            )
            return cursor.lastrowid

    def get_message(self, message_id: int) -> Optional[tuple]:
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT sender_id, recipient_id, algorithm, ciphertext, metadata "
                "FROM messages WHERE message_id = ?", (message_id,)
            ).fetchone()
            if row:
                return (row[0], row[1], row[2], row[3],
                       json.loads(row[4]) if row[4] else {})
        return None