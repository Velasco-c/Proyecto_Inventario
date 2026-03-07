def opciones(mensaje):
    while True:
        try:
            opciones = int(input(mensaje))
            return opciones
        except ValueError as e:
            print(f"Error de tipo: {e}")

def separador():
    print("="*60)

def menu_Principal():
    menu = """
        Sistema de inventario
    1 -- sirve para agregar producto
    2 -- sirve para listar productos
    3 -- sirve para actualizar cantidad
    4 -- sirve para eliminar un producto
    5 -- sirve para calcular valor total del inventario
    6 -- sirve para salir
    """
    separador()
    print(menu)
    separador()

    return opciones("Selecione una de las opciones: ")