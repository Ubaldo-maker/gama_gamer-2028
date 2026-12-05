from flask import Blueprint, request

from src.controllers.usuario_controller import crear_usuario


usuario_bp = Blueprint("usuarios", __name__)


@usuario_bp.route("/api/usuarios", methods=["POST"])
def registrar():
    datos = request.get_json()
    return crear_usuario(datos)