import os
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = BACKEND_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"sqlite+aiosqlite:///{DATA_DIR / 'talal_freight.db'}",
)

DB_ECHO = os.getenv("DB_ECHO", "false").lower() == "true"
