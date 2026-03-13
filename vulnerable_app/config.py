from __future__ import annotations

import os


class Config:
    """
    Intentionally insecure configuration choices for an educational target application.

    Do NOT copy these patterns into production systems.
    """

    # Intentionally weak/guessable secret for educational purposes.
    SECRET_KEY = os.environ.get("APP_SECRET_KEY", "dev-secret-key-change-me")

    # SQLite database file path (created locally on first run)
    DB_PATH = os.environ.get(
        "BANK_DB_PATH",
        os.path.join(os.path.dirname(__file__), "bank.db"),
    )

    # Demo setting: keep debug enabled for local-only demonstration.
    DEBUG = os.environ.get("FLASK_DEBUG", "1") == "1"

