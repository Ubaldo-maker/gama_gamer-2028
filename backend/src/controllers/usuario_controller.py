from flask import jsonify

from src.services.usuario_service import registrar_usuario
from src.validators.usuario_validator import validar_datos_usuario


def crear_usuario(datos):

    try:
        es_valido, mensaje = validar_datos_usuario(datos)

        if not es_valido:
            return jsonify({
                "mensaje": mensaje
            }), 400

        id_usuario = registrar_usuario(
            datos["nombre"],
            datos["apellido"],
            datos["correo"],
            datos["password"],
            datos["id_rol"]
        )
        if id_usuario is None:
            return jsonify({
        "mensaje": "Este correo electrónico ya está registrado"
    }), 409

        return jsonify({
            "mensaje": "Usuario registrado correctamente",
            "id_usuario": id_usuario
        }), 201

    except Exception:
        return jsonify({
            "mensaje": "Error al registrar el usuario"
        }), 500