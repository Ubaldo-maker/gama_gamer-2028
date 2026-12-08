from flask import Blueprint

from src.controllers.torneo_controller import (
    consultar_torneos,
    consultar_torneo,
    registrar_torneo,
    modificar_torneo,
    borrar_torneo
)

from src.middlewares.auth_middleware import requiere_rol

torneo_bp = Blueprint("torneos", __name__)


@torneo_bp.route("/api/torneos", methods=["GET"])
def listar():
    return consultar_torneos()


@torneo_bp.route("/api/torneos/<int:id_torneo>", methods=["GET"])
def obtener(id_torneo):
    return consultar_torneo(id_torneo)


@torneo_bp.route("/api/torneos", methods=["POST"])
@requiere_rol(1)
def registrar():
    return registrar_torneo()


@torneo_bp.route("/api/torneos/<int:id_torneo>", methods=["PUT"])
@requiere_rol(1)
def actualizar(id_torneo):
    return modificar_torneo(id_torneo)


@torneo_bp.route("/api/torneos/<int:id_torneo>", methods=["DELETE"])
@requiere_rol(1)
def eliminar(id_torneo):
    return borrar_torneo(id_torneo)