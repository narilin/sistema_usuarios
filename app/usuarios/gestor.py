from typing import Optional
from .validaciones import validar_nombre, validar_edad, validar_correo, ErrorValidacion



_usuarios: list[dict] = []
_contador_id: int = 0


def _siguiente_id() -> int:
    global _contador_id
    _contador_id += 1
    return _contador_id


def registrar_usuario(nombre: str, edad: str, correo: str) -> dict:
    nombre_val = validar_nombre(nombre)
    edad_val   = validar_edad(edad)
    correo_val = validar_correo(correo)

    if buscar_por_correo(correo_val):
        raise ValueError(f"El correo '{correo_val}' ya está registrado.")

    usuario = {
        "id":     _siguiente_id(),
        "nombre": nombre_val,
        "edad":   edad_val,
        "correo": correo_val,
    }
    _usuarios.append(usuario)
    return usuario


def listar_usuarios() -> list[dict]:
    return list(_usuarios)


def buscar_por_nombre(termino: str) -> list[dict]:
    termino = termino.strip().lower()
    return [u for u in _usuarios if termino in u["nombre"].lower()]


def buscar_por_correo(correo: str) -> Optional[dict]:
    correo = correo.strip().lower()
    for u in _usuarios:
        if u["correo"] == correo:
            return u
    return None