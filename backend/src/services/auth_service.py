from src.config.db import obtener_conexion
from werkzeug.security import check_password_hash


def autenticar_usuario(correo, password):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    id_usuario,
                    nombre,
                    apellido,
                    correo,
                    password_hash,
                    id_rol,
                    estado
                FROM usuarios
                WHERE correo = %s
                """,
                (correo,)
            )

            usuario = cursor.fetchone()

            if usuario is None:
                return None

            if usuario[6] != "Activo":
                return None

            if not check_password_hash(usuario[4], password):
                return None

            return {
                "id_usuario": usuario[0],
                "nombre": usuario[1],
                "apellido": usuario[2],
                "correo": usuario[3],
                "id_rol": usuario[5]
            }

    finally:
        conexion.close()