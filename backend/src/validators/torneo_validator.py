from datetime import date


def validar_torneo(datos):

    if not isinstance(datos, dict):
        return "Los datos del torneo no son válidos"

    campos_obligatorios = [
        "nombre",
        "descripcion",
        "fecha",
        "estado",
        "fecha_inicio_preinscripcion",
        "fecha_fin_preinscripcion"
    ]

    for campo in campos_obligatorios:
        if campo not in datos or datos[campo] in (None, ""):
            return f"El campo {campo} es obligatorio"

    nombre = datos["nombre"]
    descripcion = datos["descripcion"]
    estado = datos["estado"]

    if not isinstance(nombre, str) or not nombre.strip():
        return "El nombre del torneo no es válido"

    if not isinstance(descripcion, str):
        return "La descripción del torneo no es válida"

    estados_validos = ["Abierto", "Cerrado", "Finalizado"]

    if estado not in estados_validos:
        return "El estado del torneo no es válido"

    try:
        fecha = date.fromisoformat(datos["fecha"])
        fecha_inicio = date.fromisoformat(
            datos["fecha_inicio_preinscripcion"]
        )
        fecha_fin = date.fromisoformat(
            datos["fecha_fin_preinscripcion"]
        )

    except (ValueError, TypeError):
        return "Las fechas del torneo tienen un formato inválido"

    if fecha_fin < fecha_inicio:
        return "La fecha de cierre debe ser posterior o igual a la fecha de inicio"

    if fecha < fecha_fin:
        return "La fecha del torneo debe ser posterior o igual al cierre de preinscripciones"

    return None