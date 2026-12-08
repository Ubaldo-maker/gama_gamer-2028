from flask import Blueprint, request

from src.controllers.equipo_controller import (
    obtener_equipos,
    obtener_equipo,
    crear_equipo,
    modificar_equipo,
    borrar_equipo
)

from src.middlewares.auth_middleware import requiere_rol


equipo_bp = Blueprint("equipos", __name__)


@equipo_bp.route("/api/equipos", methods=["GET"])
def listar():
    return obtener_equipos()


@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["GET"])
def consultar_equipo(id_equipo):
    return obtener_equipo(id_equipo)


@equipo_bp.route("/api/equipos", methods=["POST"])
@requiere_rol(1)
def crear():
    datos = request.get_json()
    return crear_equipo(datos)


@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["PUT"])
@requiere_rol(1)
def actualizar(id_equipo):
    datos = request.get_json()
    return modificar_equipo(id_equipo, datos)


@equipo_bp.route("/api/equipos/<int:id_equipo>", methods=["DELETE"])
@requiere_rol(1)
def eliminar(id_equipo):
    return borrar_equipo(id_equipo)