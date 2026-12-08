from src.config.db import obtener_conexion
from psycopg.rows import dict_row


def listar_preinscripciones(id_usuario=None):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT
                    id_preinscripcion,
                    id_usuario,
                    id_torneo,
                    fecha_preinscripcion,
                    estado
                FROM preinscripciones
                WHERE (%s IS NULL OR id_usuario = %s)
                ORDER BY id_preinscripcion ASC
                """,
                (id_usuario, id_usuario)
            )

            preinscripciones = cursor.fetchall()

            return preinscripciones

    finally:
        conexion.close()


def obtener_preinscripcion_por_id(id_preinscripcion, id_usuario=None):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT *
                FROM preinscripciones
                WHERE id_preinscripcion = %s
                AND (%s IS NULL OR id_usuario = %s)
                """,
                (id_preinscripcion, id_usuario, id_usuario)
            )

            preinscripcion = cursor.fetchone()

            return preinscripcion

    finally:
        conexion.close()

        
def crear_preinscripcion(id_usuario, id_torneo, estado):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO preinscripciones (
                    id_usuario,
                    id_torneo,
                    fecha_preinscripcion,
                    estado
                )
                VALUES (%s, %s, CURRENT_TIMESTAMP, %s)
                RETURNING id_preinscripcion
                """,
                (id_usuario, id_torneo, estado)
            )

            id_preinscripcion = cursor.fetchone()[0]

            conexion.commit()

            return id_preinscripcion

    finally:
        conexion.close()


def actualizar_preinscripcion(id_preinscripcion, estado):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                UPDATE preinscripciones
                SET estado = %s
                WHERE id_preinscripcion = %s
                RETURNING id_preinscripcion
                """,
                (estado, id_preinscripcion)
            )

            resultado = cursor.fetchone()

            conexion.commit()

            return resultado[0] if resultado else None

    finally:
        conexion.close()


def eliminar_preinscripcion(id_preinscripcion):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                DELETE FROM preinscripciones
                WHERE id_preinscripcion = %s
                RETURNING id_preinscripcion
                """,
                (id_preinscripcion,)
            )

            resultado = cursor.fetchone()

            conexion.commit()

            return resultado[0] if resultado else None

    finally:
        conexion.close()