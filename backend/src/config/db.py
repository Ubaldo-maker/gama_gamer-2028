import os
import psycopg
from dotenv import load_dotenv
from pathlib import Path

# Cargar las variables del archivo .env
load_dotenv(Path(__file__).resolve().parents[3] / ".env")


def obtener_conexion():
    conexion = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return conexion