def validar_datos_usuario(datos):

    campos_obligatorios = [
        "nombre",
        "apellido",
        "correo",
        "password",
        "id_rol"
    ]

    if not isinstance(datos, dict):
        return False, "Los datos deben enviarse en formato JSON"

    for campo in campos_obligatorios:

        if campo not in datos:
            return False, f"El campo {campo} es obligatorio"

    # Validar los campos de texto
    for campo in ["nombre", "apellido", "correo", "password"]:

        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return False, f"El campo {campo} es obligatorio"

    # Limpiar espacios de los datos de texto
    datos["nombre"] = datos["nombre"].strip()
    datos["apellido"] = datos["apellido"].strip()
    datos["correo"] = datos["correo"].strip().lower()

    # Validar el formato básico del correo
    if "@" not in datos["correo"] or "." not in datos["correo"].split("@")[-1]:
        return False, "El correo electrónico no es válido"

    # Validar la contraseña
    if len(datos["password"]) < 8:
        return False, "La contraseña debe tener mínimo 8 caracteres"

    # Validar el rol
    if (
    isinstance(datos["id_rol"], bool)
    or not isinstance(datos["id_rol"], int)
    or datos["id_rol"] != 2
):
        return False, "El registro público solo permite usuarios con rol Cliente"

    return True, "Datos válidos"
   