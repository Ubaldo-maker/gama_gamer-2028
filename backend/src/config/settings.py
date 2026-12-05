import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv(Path(__file__).resolve().parents[3] / ".env")


class Config:
    SECRET_KEY = os.getenv("SESSION_SECRET")
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
