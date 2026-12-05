from flask import Blueprint, request
from src.controllers.equipo_controller import obtener_equipos
from src.controllers.equipo_controller import obtener_equipo
from src.controllers.equipo_controller import crear_equipo
from src.controllers.equipo_controller import modificar_equipo
from src.controllers.equipo_controller import borrar_equipo


equipo_bp = Blueprint("equipos", __name__)


@equipo_bp.route("/api/equipos", methods=["GET"])
def listar():
    return obtener_equipos()

@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["GET"])
def consultar_equipo(id_equipo):
    return obtener_equipo(id_equipo)


@equipo_bp.route("/api/equipos", methods=["POST"])
def crear():
    datos = request.get_json()

    return crear_equipo(datos)

@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["PUT"])
def actualizar(id_equipo):
    datos = request.get_json()

    return modificar_equipo(id_equipo, datos)


@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["DELETE"])
def eliminar(id_equipo):
    return borrar_equipo(id_equipo)