import os
from pathlib import Path

from dotenv import load_dotenv


BACKEND_MAP = Path(__file__).resolve().parent

for env_bestand in (
    BACKEND_MAP / "connection.env",
    BACKEND_MAP / ".env",
):
    if env_bestand.is_file():
        load_dotenv(env_bestand, override=False)


def _vereiste_waarde(naam: str) -> str:
    waarde = os.getenv(naam, "").strip()
    if not waarde:
        raise RuntimeError(
            f"Configuratie ontbreekt: {naam}. "
            "Vul deze in Backend/.env in."
        )
    return waarde


DB_HOST = _vereiste_waarde("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = _vereiste_waarde("DB_USER")
DB_PASSWORD = _vereiste_waarde("DB_PASSWORD")
DB_NAME = _vereiste_waarde("DB_NAME")
SECRET_KEY = _vereiste_waarde("SECRET_KEY")

if len(SECRET_KEY) < 32:
    raise RuntimeError("SECRET_KEY moet minimaal 32 tekens lang zijn.")

COOKIE_HTTPS_ONLY = os.getenv("COOKIE_HTTPS_ONLY", "false").strip().lower() in {
    "1",
    "true",
    "yes",
    "ja",
}