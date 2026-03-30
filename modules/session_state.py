"""
Session State — Auto-Resume on Bot Restart
==========================================
Saves the active download session to disk so the bot can automatically
resume from where it stopped if it crashes or restarts mid-batch.
"""

import os
import json

_DIR = os.path.join(os.path.dirname(__file__), "session_data")
_FILE = os.path.join(_DIR, "active_session.json")

os.makedirs(_DIR, exist_ok=True)


def save_session(file_hash: str, channel_id, b_name: str,
                 chat_id: int, user_id: int, raw_text7: str) -> None:
    try:
        with open(_FILE, "w", encoding="utf-8") as f:
            json.dump({
                "active": True,
                "file_hash": file_hash,
                "channel_id": channel_id,
                "b_name": b_name,
                "chat_id": chat_id,
                "user_id": user_id,
                "raw_text7": raw_text7,
            }, f)
        print(f"[Session] Saved active session: {b_name}")
    except Exception as e:
        print(f"[Session] Error saving session: {e}")


def load_session() -> dict:
    try:
        if os.path.exists(_FILE):
            with open(_FILE, encoding="utf-8") as f:
                data = json.load(f)
            if data.get("active"):
                return data
    except Exception as e:
        print(f"[Session] Error loading session: {e}")
    return {}


def clear_session() -> None:
    try:
        if os.path.exists(_FILE):
            os.remove(_FILE)
            print("[Session] Active session cleared")
    except Exception as e:
        print(f"[Session] Error clearing session: {e}")
