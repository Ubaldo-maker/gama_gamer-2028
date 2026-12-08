from flask import Blueprint

from src.controllers.reserva_controller import (
    consultar_reservas,
    consultar_reserva,
    crear_reserva
)

from src.middlewares.auth_middleware import requiere_autenticacion

reserva_bp = Blueprint("reservas", __name__)


@reserva_bp.route("/api/reservas", methods=["GET"])
@requiere_autenticacion
def listar():
    return consultar_reservas()


@reserva_bp.route("/api/reservas/<int:id_reserva>", methods=["GET"])
@requiere_autenticacion
def obtener(id_reserva):
    return consultar_reserva(id_reserva)


@reserva_bp.route("/api/reservas", methods=["POST"])
@requiere_autenticacion
def registrar():
    return crear_reserva()