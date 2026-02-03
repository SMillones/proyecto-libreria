from modulos.validaciones import get_entero, get_float, get_texto_no_vacio, get_opcion

GENEROS: tuple[str, ...] = (
    "Novela", "Ciencia", "Historia", "Fantasia", "Infantil", "Otro"
)

IVA_TASA: float = 0.19  


def cargar_datos_libro(libros_ids_usados: set[int]) -> dict:
    while True:
        libro_id = get_entero("ID del libro: ", minimo=1)
        if libro_id in libros_ids_usados:
            print("Ese ID ya existe.")
            continue
        break

    titulo = get_texto_no_vacio("Titulo: ")
    autor = get_texto_no_vacio("Autor: ")
    genero = get_opcion(f"Genero {GENEROS}: ", GENEROS)
    anio = get_entero("Año: ", minimo=0, maximo=3000)
    precio = get_float("Precio venta: ", minimo=0.0)
    stock = get_entero("Stock: ", minimo=0)

    return {
        "id": libro_id,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "anio": anio,
        "precio": precio,
        "stock": stock,
    }


def crear_venta(
    numero_boleta: int,
    items: list[dict],
    fecha: str,
    iva_tasa: float = IVA_TASA,
) -> dict:
    subtotal = round(sum(it["total"] for it in items), 2)
    iva = round(subtotal * iva_tasa, 2)
    total = round(subtotal + iva, 2)

    return {
        "n_boleta": numero_boleta,   
        "fecha": fecha,
        "items": items,
        "subtotal": subtotal,
        "iva": iva,
        "total": total,
        "iva_tasa": iva_tasa,
    }
