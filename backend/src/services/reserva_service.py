from datetime import datetime

from src.config.db import obtener_conexion
from psycopg.rows import dict_row


def listar_reservas(id_usuario=None):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT
                    r.id_reserva,
                    r.id_usuario,
                    u.nombre,
                    u.apellido,
                    r.id_equipo,
                    e.nombre AS equipo,
                    r.fecha,
                    r.hora_inicio,
                    r.hora_fin,
                    r.estado,
                    r.fecha_solicitud
                FROM reservas r
                INNER JOIN usuarios u
                    ON r.id_usuario = u.id_usuario
                INNER JOIN equipos e
                    ON r.id_equipo = e.id_equipo
                WHERE (%s IS NULL OR r.id_usuario = %s)
                ORDER BY r.id_reserva ASC
                """,
                (id_usuario, id_usuario)
            )

            reservas = cursor.fetchall()

            return reservas

    finally:
        conexion.close()

def obtener_reserva_por_id(id_reserva, id_usuario=None):

    conexion = obtener_conexion()

    try:
        with conexion.cursor(row_factory=dict_row) as cursor:

            cursor.execute(
                """
                SELECT *
                FROM reservas
                WHERE id_reserva = %s
                AND (%s IS NULL OR id_usuario = %s)
                """,
                (id_reserva, id_usuario, id_usuario)
            )

            reserva = cursor.fetchone()

            return reserva

    finally:
        conexion.close()

def registrar_reserva(id_usuario, id_equipo, fecha, hora_inicio, hora_fin):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO reservas (
                    id_usuario,
                    id_equipo,
                    fecha,
                    hora_inicio,
                    hora_fin,
                    estado,
                    fecha_solicitud
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id_reserva
                """,
                (
                    id_usuario,
                    id_equipo,
                    fecha,
                    hora_inicio,
                    hora_fin,
                    "Confirmada",
                    datetime.now()
                )
            )

            id_reserva = cursor.fetchone()[0]

            conexion.commit()

            return id_reserva

    finally:
        conexion.close()


def equipo_disponible(id_equipo, fecha, hora_inicio, hora_fin):

    conexion = obtener_conexion()

    try:
        with conexion.cursor() as cursor:

            cursor.execute(
                """
                SELECT EXISTS (
                    SELECT 1
                    FROM reservas
                    WHERE id_equipo = %s
                    AND fecha = %s
                    AND estado = 'Confirmada'
                    AND hora_inicio < %s
                    AND hora_fin > %s
                )
                """,
                (
                    id_equipo,
                    fecha,
                    hora_fin,
                    hora_inicio
                )
            )

            reserva_existente = cursor.fetchone()[0]

            return not reserva_existente

    finally:
        conexion.close()