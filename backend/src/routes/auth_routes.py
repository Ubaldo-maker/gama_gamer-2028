from flask import Blueprint, request

from src.controllers.auth_controller import iniciar_sesion, cerrar_sesion, consultar_perfil


auth_bp = Blueprint("autenticacion", __name__)


@auth_bp.route("/api/auth/login", methods=["POST"])
def login():

    datos = request.get_json()

    return iniciar_sesion(datos)

@auth_bp.route("/api/auth/logout", methods=["POST"])
def logout():

    return cerrar_sesion()

@auth_bp.route("/api/auth/perfil", methods=["GET"])
def perfil():

    return consultar_perfil()