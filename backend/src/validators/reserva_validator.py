from datetime import date, time


def validar_reserva(datos):
    if not isinstance(datos, dict):
        return "Los datos de la reserva no son válidos"

    campos_obligatorios = [
        "id_usuario",
        "id_equipo",
        "fecha",
        "hora_inicio",
        "hora_fin"
    ]

    for campo in campos_obligatorios:
        if campo not in datos or datos[campo] in (None, ""):
            return f"El campo {campo} es obligatorio"

    try:
        id_usuario = int(datos["id_usuario"])
        id_equipo = int(datos["id_equipo"])

        if id_usuario <= 0 or id_equipo <= 0:
            return "Los identificadores deben ser mayores que cero"

        fecha = date.fromisoformat(datos["fecha"])
        hora_inicio = time.fromisoformat(datos["hora_inicio"])
        hora_fin = time.fromisoformat(datos["hora_fin"])

    except (ValueError, TypeError):
        return "Los datos de la reserva tienen un formato inválido"

    if fecha < date.today():
        return "La fecha de la reserva no puede estar en el pasado"

    if hora_fin <= hora_inicio:
        return "La hora de finalización debe ser posterior a la hora de inicio"

    return None