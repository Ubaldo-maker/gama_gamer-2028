from src.config.db import obtener_conexion
from psycopg.rows import dict_row


def listar_torneos():

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT
                    id_torneo,
                    nombre,
                    descripcion,
                    fecha,
                    estado,
                    fecha_inicio_preinscripcion,
                    fecha_fin_preinscripcion
                FROM torneos
                ORDER BY id_torneo ASC
                """
            )

            torneos = cursor.fetchall()

            return torneos

    finally:
        conexion.close()



def obtener_torneo_por_id(id_torneo):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT *
                FROM torneos
                WHERE id_torneo = %s
                """,
                (id_torneo,)
            )

            torneo = cursor.fetchone()

            return torneo

    finally:
        conexion.close()



def crear_torneo(nombre, descripcion, fecha, estado,
                 fecha_inicio_preinscripcion,
                 fecha_fin_preinscripcion):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO torneos (
                    nombre,
                    descripcion,
                    fecha,
                    estado,
                    fecha_inicio_preinscripcion,
                    fecha_fin_preinscripcion
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id_torneo
                """,
                (
                    nombre,
                    descripcion,
                    fecha,
                    estado,
                    fecha_inicio_preinscripcion,
                    fecha_fin_preinscripcion
                )
            )

            id_torneo = cursor.fetchone()[0]

            conexion.commit()

            return id_torneo

    finally:
        conexion.close()



def actualizar_torneo(
    id_torneo,
    nombre,
    descripcion,
    fecha,
    estado,
    fecha_inicio_preinscripcion,
    fecha_fin_preinscripcion
):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                UPDATE torneos
                SET
                    nombre = %s,
                    descripcion = %s,
                    fecha = %s,
                    estado = %s,
                    fecha_inicio_preinscripcion = %s,
                    fecha_fin_preinscripcion = %s
                WHERE id_torneo = %s
                RETURNING id_torneo
                """,
                (
                    nombre,
                    descripcion,
                    fecha,
                    estado,
                    fecha_inicio_preinscripcion,
                    fecha_fin_preinscripcion,
                    id_torneo
                )
            )

            resultado = cursor.fetchone()

            conexion.commit()

            return resultado[0] if resultado else None

    finally:
        conexion.close()



def eliminar_torneo(id_torneo):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                DELETE FROM torneos
                WHERE id_torneo = %s
                RETURNING id_torneo
                """,
                (id_torneo,)
            )

            resultado = cursor.fetchone()

            conexion.commit()

            return resultado[0] if resultado else None

    finally:
        conexion.close()