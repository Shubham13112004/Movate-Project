import os
import platform
import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def _spring_api_url() -> str:
    configured = os.getenv("SPRING_API_BASE_URL", "http://localhost:8080/api").strip()
    is_wsl = bool(os.getenv("WSL_DISTRO_NAME")) or "microsoft" in platform.release().lower()
    parsed = urlsplit(configured)
    if is_wsl and parsed.hostname in {"localhost", "127.0.0.1"}:
        try:
            route = subprocess.check_output(
                ["ip", "route", "show", "default"], text=True, timeout=2
            )
            parts = route.split()
            gateway = parts[parts.index("via") + 1] if "via" in parts else None
            if gateway:
                netloc = f"{gateway}:{parsed.port}" if parsed.port else gateway
                return urlunsplit((parsed.scheme, netloc, parsed.path, parsed.query, parsed.fragment)).rstrip("/")
        except (OSError, subprocess.SubprocessError, ValueError):
            pass
    return configured.rstrip("/")

@dataclass(frozen=True)
class Settings:
    openrouter_api_key: str = os.getenv("OPENROUTER_API_KEY", "").strip()
    openrouter_model: str = os.getenv("OPENROUTER_MODEL", "openrouter/free").strip()
    openrouter_base_url: str = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
    openrouter_site_url: str = os.getenv("OPENROUTER_SITE_URL", "http://localhost:8080")
    openrouter_app_name: str = os.getenv("OPENROUTER_APP_NAME", "Hydro Rain Guard")
    # Retained for the optional Gemini adapter; OpenRouter is the active provider.
    api_key: str = os.getenv("GEMINI_API_KEY", "").strip()
    model: str = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
    embedding_model: str = os.getenv("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001")
    spring_api: str = _spring_api_url()
    chroma_path: str = os.getenv("CHROMA_PATH", "./data/chroma")
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "10"))
    request_timeout: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "45"))

settings = Settings()
