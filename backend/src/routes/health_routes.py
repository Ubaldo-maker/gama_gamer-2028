from flask import Blueprint
from src.controllers.health_controller import obtener_estado

health_bp = Blueprint("health", __name__)


@health_bp.route("/api/health", methods=["GET"])
def verificar_estado():
    return obtener_estado()