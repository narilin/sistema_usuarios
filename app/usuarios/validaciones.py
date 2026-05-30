class ErrorValidacion(Exception):
    """Excepción personalizada para errores de validación."""
    pass


def validar_nombre(nombre: str) -> str:
    nombre = nombre.strip()
    
    if not nombre:
        raise ErrorValidacion("El nombre no puede estar vacío.")
    if len(nombre) < 2:
        raise ErrorValidacion("El nombre debe tener al menos 2 caracteres.")
    if any(char.isdigit() for char in nombre):
        raise ErrorValidacion("El nombre no puede contener números.")

    return nombre.title()


def validar_edad(edad_str: str) -> int:
    try:
        edad = int(edad_str.strip())
    except ValueError:
        raise ErrorValidacion(f"'{edad_str}' no es una edad válida.")

    if edad < 0:
        raise ErrorValidacion("La edad no puede ser negativa.")
    if edad > 120:
        raise ErrorValidacion("La edad no puede superar 120.")

    return edad


def validar_correo(correo: str) -> str:
    correo = correo.strip().lower()

    if not correo:
        raise ErrorValidacion("El correo no puede estar vacío.")

    partes = correo.split("@")
    if len(partes) != 2 or not partes[0] or not partes[1] or "." not in partes[1]:
        raise ErrorValidacion(f"'{correo}' no es un correo válido.")

    return correo