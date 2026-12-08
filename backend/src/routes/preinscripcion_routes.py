from flask import Blueprint

from src.controllers.preinscripcion_controller import (
    consultar_preinscripciones,
    consultar_preinscripcion,
    registrar_preinscripcion,
    modificar_preinscripcion,
    borrar_preinscripcion
)

from src.middlewares.auth_middleware import (
    requiere_autenticacion,
    requiere_rol
)

preinscripcion_bp = Blueprint("preinscripciones", __name__)


@preinscripcion_bp.route("/api/preinscripciones", methods=["GET"])
@requiere_autenticacion
def listar():
    return consultar_preinscripciones()


@preinscripcion_bp.route("/api/preinscripciones/<int:id_preinscripcion>", methods=["GET"])
@requiere_autenticacion
def obtener(id_preinscripcion):
    return consultar_preinscripcion(id_preinscripcion)


@preinscripcion_bp.route("/api/preinscripciones", methods=["POST"])
@requiere_rol(2)
def registrar():
    return registrar_preinscripcion()


@preinscripcion_bp.route("/api/preinscripciones/<int:id_preinscripcion>", methods=["PUT"])
@requiere_rol(1)
def actualizar(id_preinscripcion):
    return modificar_preinscripcion(id_preinscripcion)


@preinscripcion_bp.route("/api/preinscripciones/<int:id_preinscripcion>", methods=["DELETE"])
@requiere_rol(1)
def eliminar(id_preinscripcion):
    return borrar_preinscripcion(id_preinscripcion)