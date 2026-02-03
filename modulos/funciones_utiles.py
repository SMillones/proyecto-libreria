def imprimir_libro(l: dict) -> None:
    print(
        f"ID: {l['id']} | {l['titulo']} - {l['autor']} | "
        f"Género: {l['genero']} | Año: {l['anio']} | "
        f"Precio: ${l['precio']:.2f} | Stock: {l['stock']}"
    )


def listar_libros(libros: list[dict]) -> None:
    if not libros:
        print("No hay libros registrados.")
        return
    print("\n=== INVENTARIO DE LIBROS ===")
    for l in libros:
        imprimir_libro(l)


def imprimir_venta_resumen(v: dict) -> None:
    print(
        f"Boleta N°: {v['n_boleta']} | {v['fecha']} | "
        f"Subtotal: ${v['subtotal']:.2f} | Total: ${v['total']:.2f}"
    )


def listar_ventas(ventas: list[dict]) -> None:
    if not ventas:
        print("No hay ventas registradas.")
        return
    print("\n=== HISTORIAL DE VENTAS ===")
    for v in ventas:
        imprimir_venta_resumen(v)


def imprimir_boleta(venta: dict) -> None:
    print("\n" + "=" * 60)
    print("            BOLETA LIBRERIA")
    print("=" * 60)
    print(f"Boleta N°: {venta['n_boleta']}  |  Fecha: {venta['fecha']}")
    print("-" * 60)
    print("DETALLE:")
    print("-" * 60)

    for it in venta["items"]:
        print(
            f"ID {it['libro_id']} | {it['titulo']} | "
            f"{it['cantidad']} x ${it['precio_unitario']:.2f} = ${it['total']:.2f}"
        )

    print("-" * 40)
    print(f"Subtotal: ${venta['subtotal']:.2f}")
    print(f"IVA ({int(venta['iva_tasa']*100)}%): ${venta['iva']:.2f}")
    print(f"TOTAL:    ${venta['total']:.2f}")
    print("=" * 40 + "\n")


#Recursión: sumar ingresos totales (TOTAL de cada venta)
def ingresos_totales_rec(ventas: list[dict], idx: int = 0) -> float:
    if idx >= len(ventas):
        return 0.0
    return ventas[idx]["total"] + ingresos_totales_rec(ventas, idx + 1)


#Recursión extra: valorizar inventario (precio * stock)
def valor_inventario_rec(libros: list[dict], idx: int = 0) -> float:
    if idx >= len(libros):
        return 0.0
    actual = libros[idx]["precio"] * libros[idx]["stock"]
    return actual + valor_inventario_rec(libros, idx + 1)
