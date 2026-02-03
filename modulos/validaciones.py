def get_texto_no_vacio(mensaje: str) -> str:
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: el texto no puede estar vacío.")


def get_entero(mensaje: str, minimo: int | None = None, maximo: int | None = None) -> int:
    while True:
        valor_str = input(mensaje).strip()
        try:
            valor = int(valor_str)
        except ValueError:
            print("Error: debe ser un número entero.")
            continue

        if minimo is not None and valor < minimo:
            print(f"Error: debe ser >= {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Error: debe ser <= {maximo}.")
            continue

        return valor


def get_float(mensaje: str, minimo: float | None = None) -> float:
    while True:
        valor_str = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(valor_str)
        except ValueError:
            print("Error: debe ser un número (ej: 12990.50).")
            continue

        if minimo is not None and valor < minimo:
            print(f"Error: debe ser >= {minimo}.")
            continue

        return valor


def get_opcion(mensaje: str, opciones: tuple[str, ...]) -> str:
    opciones_lower = tuple(o.lower() for o in opciones)

    while True:
        valor = input(mensaje).strip()
        if valor.lower() in opciones_lower:
            idx = opciones_lower.index(valor.lower())
            return opciones[idx]
        print(f"Opción inválida. Opciones válidas: {', '.join(opciones)}")
