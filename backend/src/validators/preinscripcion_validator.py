def validar_preinscripcion(datos):

    if not isinstance(datos, dict):
        return "Los datos de la preinscripción no son válidos"

    campos_obligatorios = [
        "id_usuario",
        "id_torneo"
    ]

    for campo in campos_obligatorios:

        if campo not in datos or datos[campo] in (None, ""):
            return f"El campo {campo} es obligatorio"

    try:
        id_usuario = int(datos["id_usuario"])
        id_torneo = int(datos["id_torneo"])

    except (ValueError, TypeError):
        return "El usuario y el torneo deben tener identificadores numéricos"

    if id_usuario <= 0 or id_torneo <= 0:
        return "Los identificadores deben ser mayores que cero"

    return None


def validar_estado_preinscripcion(estado):

    estados_validos = [
        "Pendiente",
        "Aprobada",
        "Rechazada"
    ]

    if estado not in estados_validos:
        return "El estado de la preinscripción no es válido"

    return None