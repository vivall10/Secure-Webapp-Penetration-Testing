from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass(frozen=True)
class User:
    id: int
    username: str
    password: str  # Intentionally stored in plaintext (insecure)
    balance: float


def connect(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str) -> None:
    """
    Create schema and seed demo data on first run.

    This intentionally uses insecure credential storage (plaintext passwords)
    because the application is a testing target.
    """
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)

    conn = connect(db_path)
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            balance REAL NOT NULL DEFAULT 0
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            from_user TEXT NOT NULL,
            to_user TEXT NOT NULL,
            amount REAL NOT NULL,
            note TEXT,
            created_at TEXT NOT NULL
        )
        """
    )

    # Seed demo users if the table is empty
    cur.execute("SELECT COUNT(*) AS c FROM users")
    if int(cur.fetchone()["c"]) == 0:
        demo_users = [
            ("alice", "alice123", 1250.75),
            ("bob", "bob123", 260.00),
            ("charlie", "charlie123", 50.25),
            # A deliberately weak/guessable admin credential for auth testing.
            ("admin", "admin", 9999.99),
        ]
        cur.executemany(
            "INSERT INTO users (username, password, balance) VALUES (?, ?, ?)",
            demo_users,
        )

        cur.execute(
            """
            INSERT INTO transactions (from_user, to_user, amount, note, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("system", "alice", 1250.75, "Initial deposit", datetime.utcnow().isoformat()),
        )

    conn.commit()
    conn.close()


def get_user_by_username(conn: sqlite3.Connection, username: str) -> User | None:
    cur = conn.cursor()
    cur.execute("SELECT id, username, password, balance FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    if not row:
        return None
    return User(id=row["id"], username=row["username"], password=row["password"], balance=float(row["balance"]))


def update_balance(conn: sqlite3.Connection, username: str, new_balance: float) -> None:
    cur = conn.cursor()
    cur.execute("UPDATE users SET balance = ? WHERE username = ?", (new_balance, username))
    conn.commit()


def record_transaction(
    conn: sqlite3.Connection,
    from_user: str,
    to_user: str,
    amount: float,
    note: str | None,
) -> None:
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO transactions (from_user, to_user, amount, note, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (from_user, to_user, float(amount), note, datetime.utcnow().isoformat()),
    )
    conn.commit()


def list_transactions_for_user(conn: sqlite3.Connection, username: str, limit: int = 10) -> list[sqlite3.Row]:
    cur = conn.cursor()
    cur.execute(
        """
        SELECT from_user, to_user, amount, note, created_at
        FROM transactions
        WHERE from_user = ? OR to_user = ?
        ORDER BY id DESC
        LIMIT ?
        """,
        (username, username, int(limit)),
    )
    return list(cur.fetchall())

