def validar_datos_equipo(datos):

    campos_obligatorios = [
        "nombre",
        "categoria",
        "descripcion",
        "especificaciones",
        "estado"
    ]

    if not isinstance(datos, dict):
        return False, "Los datos deben enviarse en formato JSON"

    for campo in campos_obligatorios:

        if campo not in datos or not isinstance(datos[campo], str) or not datos[campo].strip():
            return False, f"El campo {campo} es obligatorio"

        datos[campo] = datos[campo].strip()

    estados_validos = [
        "Disponible",
        "Ocupado",
        "Mantenimiento"
    ]

    if datos["estado"] not in estados_validos:
        return False, "El estado del equipo no es válido"

    return True, "Datos válidos"