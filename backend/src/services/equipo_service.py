from src.config.db import obtener_conexion
from psycopg.rows import dict_row


def listar_equipos():

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:
            cursor.execute("SELECT * FROM equipos ORDER BY id_equipo ASC")

            equipos = cursor.fetchall()

            return equipos

    finally:
        conexion.close()


def obtener_equipo_por_id(id_equipo):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                "SELECT * FROM equipos WHERE id_equipo = %s",
                (id_equipo,)
            )

            equipo = cursor.fetchone()

            return equipo

    finally:
        conexion.close()


def registrar_equipo(nombre, categoria, descripcion, especificaciones, estado):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO equipos (
                    nombre,
                    categoria,
                    descripcion,
                    especificaciones,
                    estado
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id_equipo
                """,
                (nombre, categoria, descripcion, especificaciones, estado)
            )

            id_equipo = cursor.fetchone()[0]

            conexion.commit()

            return id_equipo

    finally:
        conexion.close()


def actualizar_equipo(id_equipo, nombre, categoria, descripcion, especificaciones, estado):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                UPDATE equipos
                SET nombre = %s,
                    categoria = %s,
                    descripcion = %s,
                    especificaciones = %s,
                    estado = %s
                WHERE id_equipo = %s
                RETURNING id_equipo
                """,
                (nombre, categoria, descripcion, especificaciones, estado, id_equipo)
            )

            equipo = cursor.fetchone()

            conexion.commit()

            return equipo

    finally:
        conexion.close()


def eliminar_equipo(id_equipo):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                DELETE FROM equipos
                WHERE id_equipo = %s
                RETURNING id_equipo
                """,
                (id_equipo,)
            )

            equipo = cursor.fetchone()

            conexion.commit()

            return equipo

    finally:
        conexion.close()