from flask import request, jsonify

from src.services.torneo_service import (
    listar_torneos,
    obtener_torneo_por_id,
    crear_torneo,
    actualizar_torneo,
    eliminar_torneo
)

from src.validators.torneo_validator import validar_torneo


def consultar_torneos():

    try:
        torneos = listar_torneos()

        for torneo in torneos:
            torneo["fecha"] = torneo["fecha"].isoformat()
            torneo["fecha_inicio_preinscripcion"] = torneo["fecha_inicio_preinscripcion"].isoformat()
            torneo["fecha_fin_preinscripcion"] = torneo["fecha_fin_preinscripcion"].isoformat()

        return jsonify({
            "mensaje": "Torneos consultados correctamente",
            "torneos": torneos
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR TORNEOS: {error}")

        return jsonify({
            "mensaje": "Error al consultar los torneos"
        }), 500



def consultar_torneo(id_torneo):

    try:
        torneo = obtener_torneo_por_id(id_torneo)

        if not torneo:
            return jsonify({
                "mensaje": "El torneo no existe"
            }), 404

        torneo["fecha"] = torneo["fecha"].isoformat()
        torneo["fecha_inicio_preinscripcion"] = torneo["fecha_inicio_preinscripcion"].isoformat()
        torneo["fecha_fin_preinscripcion"] = torneo["fecha_fin_preinscripcion"].isoformat()

        return jsonify({
            "mensaje": "Torneo consultado correctamente",
            "torneo": torneo
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR TORNEO: {error}")

        return jsonify({
            "mensaje": "Error al consultar el torneo"
        }), 500



def registrar_torneo():

    datos = request.get_json(silent=True)

    error = validar_torneo(datos)

    if error:
        return jsonify({
            "mensaje": error
        }), 400

    try:
        id_torneo = crear_torneo(
            datos["nombre"].strip(),
            datos["descripcion"],
            datos["fecha"],
            datos["estado"],
            datos["fecha_inicio_preinscripcion"],
            datos["fecha_fin_preinscripcion"]
        )

        return jsonify({
            "mensaje": "Torneo registrado correctamente",
            "id_torneo": id_torneo
        }), 201

    except Exception as error:
        print(f"ERROR AL REGISTRAR TORNEO: {error}")

        return jsonify({
            "mensaje": "Error al registrar el torneo"
        }), 500


def modificar_torneo(id_torneo):

    datos = request.get_json(silent=True)

    error = validar_torneo(datos)

    if error:
        return jsonify({
            "mensaje": error
        }), 400

    try:
        id_actualizado = actualizar_torneo(
            id_torneo,
            datos["nombre"].strip(),
            datos["descripcion"],
            datos["fecha"],
            datos["estado"],
            datos["fecha_inicio_preinscripcion"],
            datos["fecha_fin_preinscripcion"]
        )

        if not id_actualizado:
            return jsonify({
                "mensaje": "El torneo no existe"
            }), 404

        return jsonify({
            "mensaje": "Torneo actualizado correctamente",
            "id_torneo": id_actualizado
        }), 200

    except Exception as error:
        print(f"ERROR AL ACTUALIZAR TORNEO: {error}")

        return jsonify({
            "mensaje": "Error al actualizar el torneo"
        }), 500


def borrar_torneo(id_torneo):

    try:
        id_eliminado = eliminar_torneo(id_torneo)

        if not id_eliminado:
            return jsonify({
                "mensaje": "El torneo no existe"
            }), 404

        return jsonify({
            "mensaje": "Torneo eliminado correctamente",
            "id_torneo": id_eliminado
        }), 200

    except Exception as error:
        print(f"ERROR AL ELIMINAR TORNEO: {error}")

        return jsonify({
            "mensaje": "No se pudo eliminar el torneo"
        }), 409