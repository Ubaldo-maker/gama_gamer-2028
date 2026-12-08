from flask import jsonify, session

from src.services.auth_service import autenticar_usuario
from src.services.usuario_service import obtener_perfil_usuario



def iniciar_sesion(datos):

    if not isinstance(datos, dict):
        return jsonify({
            "mensaje": "Debes enviar los datos en formato JSON"
        }), 400

    correo = datos.get("correo")
    password = datos.get("password")

    if not isinstance(correo, str) or not correo.strip():
        return jsonify({
            "mensaje": "El correo electrónico es obligatorio"
        }), 400

    if not isinstance(password, str) or not password:
        return jsonify({
            "mensaje": "La contraseña es obligatoria"
        }), 400

    try:
        usuario = autenticar_usuario(
            correo.strip().lower(),
            password
        )

        if usuario is None:
            return jsonify({
                "mensaje": "Correo o contraseña incorrectos"
            }), 401
        session.clear()

        session["id_usuario"] = usuario["id_usuario"]
        session["nombre"] = usuario["nombre"]
        session["id_rol"] = usuario["id_rol"]
        

        return jsonify({
            "mensaje": "Inicio de sesión correcto",
            "usuario": usuario
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al iniciar sesión"
        }), 500

def cerrar_sesion():

    session.clear()

    return jsonify({
        "mensaje": "Sesión cerrada correctamente"
    }), 200


def consultar_perfil():

    id_usuario = session.get("id_usuario")

    if id_usuario is None:
        return jsonify({
            "mensaje": "Debes iniciar sesión para consultar tu perfil"
        }), 401

    try:
        usuario = obtener_perfil_usuario(id_usuario)

        if usuario is None:
            return jsonify({
                "mensaje": "Usuario no encontrado"
            }), 404

        return jsonify({
            "mensaje": "Perfil consultado correctamente",
            "usuario": usuario
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al consultar el perfil"
        }), 500