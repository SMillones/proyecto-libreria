from datetime import date

from modulos.datos_basicos import cargar_datos_libro, crear_venta, IVA_TASA
from modulos.funciones_utiles import (
    imprimir_libro,
    listar_libros,
    listar_ventas,
    imprimir_boleta,
    ingresos_totales_rec,
    valor_inventario_rec,
)

from modulos.validaciones import get_entero, get_float, get_texto_no_vacio


def buscar_libro_por_id(libros: list[dict], libro_id: int) -> dict | None:
    for l in libros:
        if l["id"] == libro_id:
            return l
    return None


def registrar_libro(libros: list[dict], libros_ids_usados: set[int]) -> None:
    libro = cargar_datos_libro(libros_ids_usados)
    libros.append(libro)
    libros_ids_usados.add(libro["id"])
    print("Libro registrado:")
    imprimir_libro(libro)


def mostrar_inventario(libros: list[dict]) -> None:
    listar_libros(libros)


def actualizar_libro(libros: list[dict]) -> None:
    if not libros:
        print("No hay libros para actualizar.")
        return

    libro_id = get_entero("ID del libro a actualizar: ", minimo=1)
    libro = buscar_libro_por_id(libros, libro_id)
    if libro is None:
        print("Libro no encontrado.")
        return

    print("Libro actual:")
    imprimir_libro(libro)

    print("\n¿Qué deseas actualizar?")
    print("1) Título")
    print("2) Autor")
    print("3) Precio")
    print("4) Stock")
    opcion = get_entero("Elige (1-4): ", minimo=1, maximo=4)

    if opcion == 1:
        libro["titulo"] = get_texto_no_vacio("Nuevo título: ")
    elif opcion == 2:
        libro["autor"] = get_texto_no_vacio("Nuevo autor: ")
    elif opcion == 3:
        libro["precio"] = get_float("Nuevo precio: ", minimo=0.0)
    else:
        libro["stock"] = get_entero("Nuevo stock: ", minimo=0)

    print("Libro actualizado:")
    imprimir_libro(libro)


def eliminar_libro(libros: list[dict], libros_ids_usados: set[int]) -> None:
    if not libros:
        print("No hay libros para eliminar.")
        return

    libro_id = get_entero("ID del libro a eliminar: ", minimo=1)
    libro = buscar_libro_por_id(libros, libro_id)
    if libro is None:
        print("Libro no encontrado.")
        return

    libros.remove(libro)
    libros_ids_usados.discard(libro_id)
    print("Libro eliminado.")


def registrar_venta(libros: list[dict], ventas: list[dict]) -> None:
    if not libros:
        print("No hay inventario. Registra libros primero.")
        return

    print("\n=== REGISTRAR VENTA ===")
    print("Agrega ítems a la venta. Para terminar, ingresa ID 0.")

    items: list[dict] = []
    fecha = date.today().isoformat()

    while True:
        libro_id = get_entero("ID libro (0 para finalizar): ", minimo=0)
        if libro_id == 0:
            break  

        libro = buscar_libro_por_id(libros, libro_id)
        if libro is None:
            print("Libro no encontrado.")
            continue 

        if libro["stock"] <= 0:
            print("No hay stock disponible.")
            continue

        cantidad = get_entero("Cantidad: ", minimo=1)
        if cantidad > libro["stock"]:
            print(f"Stock insuficiente. Disponible: {libro['stock']}")
            continue

        total_item = round(libro["precio"] * cantidad, 2)
        item = {
            "libro_id": libro["id"],
            "titulo": libro["titulo"],
            "cantidad": cantidad,
            "precio_unitario": libro["precio"],
            "total": total_item,
        }
        items.append(item)

        libro["stock"] -= cantidad
        print(f"Agregado: {libro['titulo']} x{cantidad} (${total_item:.2f})")

    if not items:
        print("Venta cancelada (no se agregaron ítems).")
        return

    #N° boleta automático
    numero_boleta = len(ventas) + 1

    venta = crear_venta(numero_boleta, items, fecha, iva_tasa=IVA_TASA)
    ventas.append(venta)

    imprimir_boleta(venta)


def mostrar_ventas(ventas: list[dict]) -> None:
    listar_ventas(ventas)


def reportes(libros: list[dict], ventas: list[dict]) -> None:
    ingresos = ingresos_totales_rec(ventas)     
    valor_inv = valor_inventario_rec(libros)    

    print("\n=== REPORTES ===")
    print(f"Ingreso total con IVA): ${ingresos:.2f}")
    print(f"Valor inventario (precio en el total de stock): ${valor_inv:.2f}")
