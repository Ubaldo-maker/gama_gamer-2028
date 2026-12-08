from flask import request, jsonify, session

from src.services.preinscripcion_service import (
    listar_preinscripciones,
    obtener_preinscripcion_por_id,
    crear_preinscripcion,
    actualizar_preinscripcion,
    eliminar_preinscripcion
)

from src.validators.preinscripcion_validator import (
    validar_preinscripcion,
    validar_estado_preinscripcion
)


def consultar_preinscripciones():

    try:
        id_rol = session.get("id_rol")
        id_usuario = session.get("id_usuario")

        if id_rol == 1:
            preinscripciones = listar_preinscripciones()
        else:
            preinscripciones = listar_preinscripciones(id_usuario)

        for preinscripcion in preinscripciones:
            preinscripcion["fecha_preinscripcion"] = (
                preinscripcion["fecha_preinscripcion"].isoformat()
            )

        return jsonify({
            "mensaje": "Preinscripciones consultadas correctamente",
            "preinscripciones": preinscripciones
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR PREINSCRIPCIONES: {error}")

        return jsonify({
            "mensaje": "Error al consultar las preinscripciones"
        }), 500


def consultar_preinscripcion(id_preinscripcion):

    try:
        id_rol = session.get("id_rol")
        id_usuario = session.get("id_usuario")

        if id_rol == 1:
            preinscripcion = obtener_preinscripcion_por_id(
                id_preinscripcion
            )
        else:
            preinscripcion = obtener_preinscripcion_por_id(
                id_preinscripcion,
                id_usuario
            )

        if not preinscripcion:
            return jsonify({
                "mensaje": "Preinscripción no encontrada"
            }), 404

        preinscripcion["fecha_preinscripcion"] = (
            preinscripcion["fecha_preinscripcion"].isoformat()
        )

        return jsonify({
            "mensaje": "Preinscripción consultada correctamente",
            "preinscripcion": preinscripcion
        }), 200

    except Exception as error:
        print(f"ERROR AL CONSULTAR PREINSCRIPCIÓN: {error}")

        return jsonify({
            "mensaje": "Error al consultar la preinscripción"
        }), 500


def registrar_preinscripcion():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "mensaje": "Debes enviar los datos en formato JSON"
        }), 400

    # El usuario se obtiene de la sesión.
    id_usuario = session.get("id_usuario")

    datos["id_usuario"] = id_usuario

    error_validacion = validar_preinscripcion(datos)

    if error_validacion:
        return jsonify({
            "mensaje": error_validacion
        }), 400

    try:
        id_torneo = int(datos["id_torneo"])

        id_preinscripcion = crear_preinscripcion(
            id_usuario,
            id_torneo,
            "Pendiente"
        )

        return jsonify({
            "mensaje": "Preinscripción registrada correctamente",
            "id_preinscripcion": id_preinscripcion
        }), 201

    except Exception as error:
        print(f"ERROR AL REGISTRAR PREINSCRIPCIÓN: {error}")

        return jsonify({
            "mensaje": "Error al registrar la preinscripción"
        }), 500


def modificar_preinscripcion(id_preinscripcion):

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict) or "estado" not in datos:
        return jsonify({
            "mensaje": "El estado es obligatorio"
        }), 400

    error_estado = validar_estado_preinscripcion(datos["estado"])

    if error_estado:
        return jsonify({
            "mensaje": error_estado
        }), 400

    try:
        resultado = actualizar_preinscripcion(
            id_preinscripcion,
            datos["estado"]
        )

        if resultado is None:
            return jsonify({
                "mensaje": "Preinscripción no encontrada"
            }), 404

        return jsonify({
            "mensaje": "Preinscripción actualizada correctamente"
        }), 200

    except Exception as error:
        print(f"ERROR AL ACTUALIZAR PREINSCRIPCIÓN: {error}")

        return jsonify({
            "mensaje": "Error al actualizar la preinscripción"
        }), 500


def borrar_preinscripcion(id_preinscripcion):

    try:
        resultado = eliminar_preinscripcion(id_preinscripcion)

        if resultado is None:
            return jsonify({
                "mensaje": "Preinscripción no encontrada"
            }), 404

        return jsonify({
            "mensaje": "Preinscripción eliminada correctamente"
        }), 200

    except Exception as error:
        print(f"ERROR AL ELIMINAR PREINSCRIPCIÓN: {error}")

        return jsonify({
            "mensaje": "Error al eliminar la preinscripción"
        }), 500