from __future__ import annotations

from dataclasses import asdict

from flask import Flask, abort, redirect, render_template, request, session, url_for

from .config import Config
from .database import (
    connect,
    get_user_by_username,
    init_db,
    list_transactions_for_user,
    record_transaction,
    update_balance,
)


def create_app() -> Flask:
    app = Flask(__name__, template_folder="templates")
    app.config.from_object(Config)

    # Intentionally initialize DB at startup for an easy demo.
    init_db(app.config["DB_PATH"])

    @app.get("/")
    def index():
        if session.get("username"):
            return redirect(url_for("dashboard"))
        return redirect(url_for("login"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        """
        Intentionally vulnerable login endpoint.

        Vulnerabilities:
        - SQL Injection: builds SQL using string formatting.
        - Weak authentication logic: includes a "master password" and weak comparison rules.
        - No rate limiting / brute-force protection.
        """
        error = None

        if request.method == "POST":
            username = (request.form.get("username") or "").strip()
            password = request.form.get("password") or ""

            # WEAK AUTH LOGIC (intentional):
            # - master password bypass for any user
            # - case-insensitive username matching (creates ambiguity)
            master_password = "letmein"

            conn = connect(app.config["DB_PATH"])
            cur = conn.cursor()

            # SQLi (intentional): interpolating user-controlled input directly into SQL.
            # Example bypass payloads:
            # - username: ' OR '1'='1' --
            # - password: anything
            query = (
                "SELECT id, username, password, balance FROM users "
                f"WHERE username = '{username}' AND password = '{password}'"
            )

            try:
                cur.execute(query)
                row = cur.fetchone()
            except Exception as ex:  # intentionally broad for demo
                # In real applications, do not leak raw DB errors to users.
                error = f"Database error: {ex}"
                row = None

            # Weak authentication fallback: master password grants access if username exists.
            if not row and password == master_password:
                u = get_user_by_username(conn, username.lower())
                if u:
                    row = {"id": u.id, "username": u.username, "password": u.password, "balance": u.balance}

            if row:
                session["username"] = row["username"]
                conn.close()
                return redirect(url_for("dashboard"))

            conn.close()
            if not error:
                error = "Invalid credentials."

        return render_template("login.html", error=error)

    @app.get("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.get("/dashboard")
    def dashboard():
        username = session.get("username")
        if not username:
            return redirect(url_for("login"))

        conn = connect(app.config["DB_PATH"])
        user = get_user_by_username(conn, username)
        if not user:
            conn.close()
            session.clear()
            return redirect(url_for("login"))

        txns = list_transactions_for_user(conn, username, limit=10)
        conn.close()
        return render_template("dashboard.html", user=asdict(user), transactions=txns)

    @app.route("/transfer", methods=["GET", "POST"])
    def transfer():
        """
        Intentionally vulnerable transfer endpoint.

        Vulnerabilities:
        - Improper input validation: weak handling of amount/recipient; allows negative amounts.
        - Stored/Reflected XSS: user-controlled note is rendered unsafely in the UI.
        """
        username = session.get("username")
        if not username:
            return redirect(url_for("login"))

        message = None
        conn = connect(app.config["DB_PATH"])
        user = get_user_by_username(conn, username)
        if not user:
            conn.close()
            abort(401)

        if request.method == "POST":
            to_user = (request.form.get("to_user") or "").strip()
            amount_raw = (request.form.get("amount") or "").strip()
            note = request.form.get("note") or ""

            # Improper input validation (intentional):
            # - accepts non-existent recipients
            # - accepts negative amounts (can credit attacker)
            # - does not enforce sufficient funds
            try:
                amount = float(amount_raw)
            except ValueError:
                amount = 0.0

            # Apply transfer (intentionally unsafe business logic)
            new_sender_balance = float(user.balance) - amount
            update_balance(conn, user.username, new_sender_balance)

            recipient = get_user_by_username(conn, to_user)
            if recipient:
                update_balance(conn, recipient.username, float(recipient.balance) + amount)

            record_transaction(conn, user.username, to_user or "(unknown)", amount, note)

            # Reflected XSS sink: the template renders this "note" unsafely (|safe).
            message = f"Transfer submitted to <b>{to_user}</b> for <b>{amount}</b>. Note: {note}"

            # refresh user
            user = get_user_by_username(conn, username) or user

        conn.close()
        return render_template("transfer.html", user=asdict(user), message=message)

    @app.get("/search")
    def search():
        """
        Intentionally vulnerable reflected XSS endpoint.

        Vulnerability:
        - Reflected XSS: query parameter is reflected to the page without proper escaping.
        """
        q = request.args.get("q", "")
        return render_template("search.html", q=q)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=app.config["DEBUG"])

