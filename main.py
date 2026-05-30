from app import APP_NAME, APP_VERSION
from app.config import get_admin_user
from app.usuarios import (
    registrar_usuario,
    listar_usuarios,
    buscar_por_nombre,
    buscar_por_correo,
    ErrorValidacion,
)




def encabezado():
    
    print(f"  {APP_NAME}  v{APP_VERSION}")
    print(f"  Administrador: {get_admin_user()}")
    


def mostrar_menu() -> str:
 
    print("  MENÚ PRINCIPAL")
    print("  1.Registrar usuario")
    print("  2.Listar todos los usuarios")
    print("  3.Buscar usuario por nombre")
    print("  4.Buscar usuario por correo")
    print("  5. Salir")
    return input("  Seleccione una opción: ").strip()


def formatear_usuario(usuario: dict) -> str:
    return (
        f"  ID     : {usuario['id']}\n"
        f"  Nombre : {usuario['nombre']}\n"
        f"  Edad   : {usuario['edad']} años\n"
        f"  Correo : {usuario['correo']}"
    )


def accion_registrar():
    print("  REGISTRAR NUEVO USUARIO")
    try:
        nombre = input("  Nombre completo : ")
        edad   = input("  Edad            : ")
        correo = input("  Correo          : ")
        usuario = registrar_usuario(nombre, edad, correo)
        print(f"\n   Usuario registrado exitosamente:")
        print(formatear_usuario(usuario))
    except ErrorValidacion as e:
        print(f"\n  Error de validación: {e}")
    except ValueError as e:
        print(f"\n   {e}")


def accion_listar():
    print("  LISTA DE USUARIOS")
    usuarios = listar_usuarios()
    if not usuarios:
        print("  (No hay usuarios registrados aún)")
        return
    for i, u in enumerate(usuarios, start=1):
        print(f"\n  [{i}]")
        print(formatear_usuario(u))


def accion_buscar_nombre():
    print("  BUSCAR POR NOMBRE")
    termino = input("  Ingrese nombre o parte del nombre: ").strip()
    if not termino:
        print("  Debe ingresar un término de búsqueda.")
        return
    resultados = buscar_por_nombre(termino)
    if not resultados:
        print(f"  No se encontraron usuarios con '{termino}'.")
    else:
        print(f"\n  Se encontraron {len(resultados)} resultado(s):")
        for u in resultados:
            print(formatear_usuario(u))


def accion_buscar_correo():
    print("  BUSCAR POR CORREO")
    correo = input("  Ingrese el correo: ").strip()
    if not correo:
        print("   Debe ingresar un correo.")
        return
    usuario = buscar_por_correo(correo)
    if not usuario:
        print(f"  No se encontró ningún usuario con '{correo}'.")
    else:
        print("\n  Usuario encontrado:")
        print(formatear_usuario(usuario))


ACCIONES = {
    "1": accion_registrar,
    "2": accion_listar,
    "3": accion_buscar_nombre,
    "4": accion_buscar_correo,
}


def main():
    encabezado()
    while True:
        opcion = mostrar_menu()
        if opcion == "5":
            print(f"\n  ¡Hasta luego! — {APP_NAME}\n")
            break
        elif opcion in ACCIONES:
            ACCIONES[opcion]()
        else:
            print(" Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()