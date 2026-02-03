from modulos.validaciones import get_entero
from modulos.gestion_datos import (
    registrar_libro,
    mostrar_inventario,
    actualizar_libro,
    eliminar_libro,
    registrar_venta,
    mostrar_ventas,
    reportes,
)

def ejecutar_menu(libros: list[dict], ventas: list[dict], libros_ids_usados: set[int]) -> None:
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1) Registrar libro")
        print("2) Inventario")
        print("3) Actualizar libro")
        print("4) Eliminar libro")
        print("5) Generar venta con boleta")
        print("6) Listar ventas")
        print("7) Reportes")
        print("0) Salir")

        opcion = get_entero("Elige una opcion: ", minimo=0, maximo=7)

        if opcion == 0:
            print("Saliendo...")
            break

        if opcion in (2, 3, 4, 5) and not libros:
            print("No hay libros registrados. Agrega libros primero.")
            continue

        if opcion == 6 and not ventas:
            print("No hay ventas registradas.")
            continue

        if opcion == 1:
            registrar_libro(libros, libros_ids_usados)
        elif opcion == 2:
            mostrar_inventario(libros)
        elif opcion == 3:
            actualizar_libro(libros)
        elif opcion == 4:
            eliminar_libro(libros, libros_ids_usados)
        elif opcion == 5:
            registrar_venta(libros, ventas)
        elif opcion == 6:
            mostrar_ventas(ventas)
        elif opcion == 7:
            reportes(libros, ventas)
