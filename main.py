from modulos.menu import ejecutar_menu

def main() -> None:
    libros = []                 
    ventas = []                 
    libros_ids_usados = set()   

    ejecutar_menu(libros, ventas, libros_ids_usados)

main()
