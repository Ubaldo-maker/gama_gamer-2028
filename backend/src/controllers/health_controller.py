from src.config.db import obtener_conexion
from src.services.health_service import obtener_mensaje_estado


def obtener_estado():

    try:
        conexion = obtener_conexion()
        conexion.close()

        return {
            "mensaje": obtener_mensaje_estado(),
            "estado": "activo",
            "base_datos": "conectada"
        }, 200

    except Exception:
        return {
            "mensaje": "Error al conectar con la base de datos",
            "estado": "error",
            "base_datos": "desconectada"
        }, 500