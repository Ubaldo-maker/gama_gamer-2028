from functools import wraps
from flask import session, jsonify


def requiere_autenticacion(funcion):

    @wraps(funcion)
    def decorador(*args, **kwargs):

        if session.get("id_usuario") is None:
            return jsonify({
                "mensaje": "Debes iniciar sesión para realizar esta acción"
            }), 401

        return funcion(*args, **kwargs)

    return decorador


def requiere_rol(*roles_permitidos):

    def decorador_rol(funcion):

        @wraps(funcion)
        def decorador(*args, **kwargs):

            if session.get("id_usuario") is None:
                return jsonify({
                    "mensaje": "Debes iniciar sesión"
                }), 401

            id_rol = session.get("id_rol")

            if id_rol not in roles_permitidos:
                return jsonify({
                    "mensaje": "No tienes permisos para realizar esta acción"
                }), 403

            return funcion(*args, **kwargs)

        return decorador

    return decorador_rol