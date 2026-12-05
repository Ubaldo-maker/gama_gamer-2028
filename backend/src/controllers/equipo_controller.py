from flask import jsonify
from src.services.equipo_service import listar_equipos
from src.services.equipo_service import obtener_equipo_por_id
from src.services.equipo_service import registrar_equipo
from src.services.equipo_service import actualizar_equipo
from src.services.equipo_service import eliminar_equipo
from src.validators.equipo_validator import validar_datos_equipo




def obtener_equipos():

    try:
        equipos = listar_equipos()

        return jsonify({
            "mensaje": "Equipos consultados correctamente",
            "total": len(equipos),
            "equipos": equipos
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al consultar los equipos"
        }), 500

def obtener_equipo(id_equipo):

    try:
        equipo = obtener_equipo_por_id(id_equipo)

        if equipo is None:
            return jsonify({
                "mensaje": "Equipo no encontrado"
            }), 404

        return jsonify({
            "mensaje": "Equipo consultado correctamente",
            "equipo": equipo
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al consultar el equipo"
        }), 500


def crear_equipo(datos):

    try:
        es_valido, mensaje = validar_datos_equipo(datos)

        if not es_valido:
            return jsonify({
                "mensaje": mensaje
            }), 400

        id_equipo = registrar_equipo(
            datos["nombre"],
            datos["categoria"],
            datos["descripcion"],
            datos["especificaciones"],
            datos["estado"]
        )

        return jsonify({
            "mensaje": "Equipo registrado correctamente",
            "id_equipo": id_equipo
        }), 201

    except Exception:
        return jsonify({
            "mensaje": "Error al registrar el equipo"
        }), 500


def modificar_equipo(id_equipo, datos):

    try:
        es_valido, mensaje = validar_datos_equipo(datos)

        if not es_valido:
            return jsonify({
                "mensaje": mensaje
            }), 400

        equipo = actualizar_equipo(
            id_equipo,
            datos["nombre"],
            datos["categoria"],
            datos["descripcion"],
            datos["especificaciones"],
            datos["estado"]
        )

        if equipo is None:
            return jsonify({
                "mensaje": "Equipo no encontrado"
            }), 404

        return jsonify({
            "mensaje": "Equipo actualizado correctamente",
            "id_equipo": equipo[0]
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al actualizar el equipo"
        }), 500


def borrar_equipo(id_equipo):

    try:
        equipo = eliminar_equipo(id_equipo)

        if equipo is None:
            return jsonify({
                "mensaje": "Equipo no encontrado"
            }), 404

        return jsonify({
            "mensaje": "Equipo eliminado correctamente",
            "id_equipo": equipo[0]
        }), 200

    except Exception:
        return jsonify({
            "mensaje": "Error al eliminar el equipo"
        }), 500