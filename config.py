"""Application configuration loader using environment variables."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def _load_env_file(env_path: Path) -> None:
    """Load key=value pairs from .env if python-dotenv is unavailable or installed."""
    try:
        from dotenv import load_dotenv

        load_dotenv(env_path)
        return
    except ImportError:
        pass

    if not env_path.is_file():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


_load_env_file(BASE_DIR / ".env")


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    """Base configuration for the portfolio Flask application."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-before-production")
    FLASK_ENV = os.environ.get("FLASK_ENV", "development")
    DEBUG = _as_bool(os.environ.get("FLASK_DEBUG"), default=False)

    # SQLite database path for contact form submissions
    DATABASE_PATH = os.environ.get(
        "DATABASE_PATH", str(BASE_DIR / "instance" / "portfolio.db")
    )

    # Path to downloadable resume PDF inside static/files/
    RESUME_FOLDER = str(BASE_DIR / "static" / "files")
    RESUME_FILENAME = os.environ.get("RESUME_FILENAME", "resume.pdf")

    # Cookie security defaults (enable HTTPS cookies in production)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _as_bool(os.environ.get("SESSION_COOKIE_SECURE"), default=False)
