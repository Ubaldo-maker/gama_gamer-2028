from flask import jsonify, request, session

from src.services.reserva_service import (
    listar_reservas,
    obtener_reserva_por_id,
    registrar_reserva,
    equipo_disponible
)

from src.validators.reserva_validator import validar_reserva


def consultar_reservas():

    try:
        id_rol = session.get("id_rol")
        id_usuario = session.get("id_usuario")

        if id_rol == 1:
            reservas = listar_reservas()
        else:
            reservas = listar_reservas(id_usuario)

        for reserva in reservas:
            for campo in ["hora_inicio", "hora_fin"]:
                if reserva[campo] is not None:
                    reserva[campo] = reserva[campo].isoformat()

            if reserva["fecha"] is not None:
                reserva["fecha"] = reserva["fecha"].isoformat()

            if reserva["fecha_solicitud"] is not None:
                reserva["fecha_solicitud"] = (
                    reserva["fecha_solicitud"].isoformat()
                )

        return jsonify({
            "mensaje": "Reservas consultadas correctamente",
            "reservas": reservas
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR RESERVAS: {error}")

        return jsonify({
            "mensaje": "Error al consultar las reservas"
        }), 500


def consultar_reserva(id_reserva):

    try:
        id_rol = session.get("id_rol")
        id_usuario = session.get("id_usuario")

        if id_rol == 1:
            reserva = obtener_reserva_por_id(id_reserva)
        else:
            reserva = obtener_reserva_por_id(
                id_reserva,
                id_usuario
            )

        if reserva is None:
            return jsonify({
                "mensaje": "Reserva no encontrada"
            }), 404

        for campo in ["hora_inicio", "hora_fin"]:
            if reserva[campo] is not None:
                reserva[campo] = reserva[campo].isoformat()

        if reserva["fecha"] is not None:
            reserva["fecha"] = reserva["fecha"].isoformat()

        if reserva["fecha_solicitud"] is not None:
            reserva["fecha_solicitud"] = (
                reserva["fecha_solicitud"].isoformat()
            )

        return jsonify({
            "mensaje": "Reserva consultada correctamente",
            "reserva": reserva
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR UNA RESERVA: {error}")

        return jsonify({
            "mensaje": "Error al consultar la reserva"
        }), 500


def crear_reserva():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "mensaje": "Debes enviar los datos en formato JSON"
        }), 400

    # El usuario se obtiene de la sesión, no de lo enviado
    # por el cliente en la solicitud.
    datos["id_usuario"] = session.get("id_usuario")

    error = validar_reserva(datos)

    if error:
        return jsonify({
            "mensaje": error
        }), 400

    try:
        disponible = equipo_disponible(
            int(datos["id_equipo"]),
            datos["fecha"],
            datos["hora_inicio"],
            datos["hora_fin"]
        )

        if not disponible:
            return jsonify({
                "mensaje": "El equipo ya está reservado en ese horario"
            }), 409

        id_reserva = registrar_reserva(
            session.get("id_usuario"),
            int(datos["id_equipo"]),
            datos["fecha"],
            datos["hora_inicio"],
            datos["hora_fin"]
        )

        return jsonify({
            "mensaje": "Reserva registrada correctamente",
            "id_reserva": id_reserva
        }), 201

    except Exception as error:
        print(f"ERROR AL REGISTRAR RESERVA: {error}")

        return jsonify({
            "mensaje": "Error al registrar la reserva"
        }), 500