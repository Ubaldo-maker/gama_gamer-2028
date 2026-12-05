from src.config.db import obtener_conexion
from werkzeug.security import generate_password_hash
def registrar_usuario(nombre, apellido, correo, password, id_rol):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            # Comprobar si el correo ya está registrado
            cursor.execute(
                """
                SELECT id_usuario
                FROM usuarios
                WHERE correo = %s
                """,
                (correo,)
            )

            usuario_existente = cursor.fetchone()

            if usuario_existente:
                return None

        password_hash = generate_password_hash(password)

        with conexion.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO usuarios (
                    nombre,
                    apellido,
                    correo,
                    password_hash,
                    id_rol,
                    estado
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id_usuario
                """,
                (
                    nombre,
                    apellido,
                    correo,
                    password_hash,
                    id_rol,
                    "Activo"
                )
            )

            id_usuario = cursor.fetchone()[0]
            conexion.commit()

            return id_usuario

    finally:
        conexion.close()