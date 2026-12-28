"""Main Flask application entry point for the developer portfolio."""

import os
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

# pyrefly: ignore[missing-import]
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)

from config import Config
from portfolio_data import (
    ABOUT,
    ACHIEVEMENTS,
    CERTIFICATES,
    EDUCATION,
    EXPERIENCE,
    FRESHER_HIGHLIGHTS,
    PROFILE,
    PROJECTS,
    SITE_META,
    SKILLS,
)

EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def create_app(config_class: type[Config] = Config) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    _init_db(app.config["DATABASE_PATH"])

    @app.after_request
    def add_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        return response

    @app.route("/", methods=["GET"])
    def home():
        return render_template(
            "index.html",
            meta=SITE_META,
            profile=PROFILE,
            about=ABOUT,
            skills=SKILLS,
            projects=PROJECTS,
            education=EDUCATION,
            certificates=CERTIFICATES,
            achievements=ACHIEVEMENTS,
            experience=EXPERIENCE,
            fresher=FRESHER_HIGHLIGHTS,
            current_year=datetime.now().year,
        )

    @app.route("/contact", methods=["POST"])
    def contact():
        is_ajax = (
            request.headers.get("X-Requested-With") == "XMLHttpRequest"
            or request.accept_mimetypes.best == "application/json"
            or request.is_json
        )

        payload = request.get_json(silent=True) if request.is_json else request.form

        # Basic honeypot check to block automated spam bots silently
        if (payload.get("website") or "").strip():
            msg = "Thank you! Your message has been received."
            if is_ajax:
                return jsonify({"ok": True, "message": msg}), 200
            flash(msg, "success")
            return redirect(url_for("home", _anchor="contact"))

        name = (payload.get("name") or "").strip()
        email = (payload.get("email") or "").strip()
        subject = (payload.get("subject") or "").strip()
        message = (payload.get("message") or "").strip()

        errors = _validate_contact_input(name, email, subject, message)
        if errors:
            if is_ajax:
                return jsonify({"ok": False, "errors": errors, "message": errors[0]}), 400
            for err in errors:
                flash(err, "error")
            return redirect(url_for("home", _anchor="contact"))

        _save_contact_message(app.config["DATABASE_PATH"], name, email, subject, message)

        success_msg = (
            f"Thank you, {name}! Your message has been saved successfully. "
            "I will get back to you soon."
        )
        if is_ajax:
            return jsonify({"ok": True, "message": success_msg}), 201

        flash(success_msg, "success")
        return redirect(url_for("home", _anchor="contact"))

    @app.route("/download-resume", methods=["GET"])
    def download_resume():
        resume_dir = Path(app.config["RESUME_FOLDER"])
        resume_file = app.config["RESUME_FILENAME"]
        target = resume_dir / resume_file

        if not target.is_file():
            flash("Resume file is currently unavailable. Please contact me directly.", "error")
            return redirect(url_for("home", _anchor="resume"))

        return send_from_directory(
            directory=str(resume_dir),
            path=resume_file,
            as_attachment=True,
            download_name=PROFILE.get("resume_download_name", resume_file),
            mimetype="application/pdf",
        )

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "developer-portfolio"}), 200

    @app.errorhandler(404)
    def page_not_found(_error):
        return (
            render_template(
                "404.html",
                meta=SITE_META,
                profile=PROFILE,
                current_year=datetime.now().year,
            ),
            404,
        )

    return app


def _validate_contact_input(name: str, email: str, subject: str, message: str) -> list[str]:
    """Validate contact form fields and return a list of user-friendly errors."""
    errors: list[str] = []
    if len(name) < 2 or len(name) > 80:
        errors.append("Please enter a valid name (2 to 80 characters).")
    if not email or len(email) > 120 or not EMAIL_REGEX.match(email):
        errors.append("Please enter a valid email address.")
    if len(subject) < 3 or len(subject) > 150:
        errors.append("Please enter a subject (3 to 150 characters).")
    if len(message) < 10 or len(message) > 2000:
        errors.append("Please enter a message between 10 and 2000 characters.")
    return errors


def _init_db(db_path: str) -> None:
    """Ensure the SQLite directory and contact_messages table exist."""
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(db_file)) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def _save_contact_message(
    db_path: str, name: str, email: str, subject: str, message: str
) -> None:
    """Persist a validated contact form submission into SQLite."""
    timestamp = datetime.now(timezone.utc).isoformat()
    with closing(sqlite3.connect(db_path)) as conn:
        conn.execute(
            """
            INSERT INTO contact_messages (name, email, subject, message, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, email, subject, message, timestamp),
        )
        conn.commit()


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=app.config["DEBUG"])
