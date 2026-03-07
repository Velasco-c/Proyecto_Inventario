from Dates import load_data,save_data,Products
from utilities import separador

def whole(Message):
    while True:
        try:
            Whole = int(input(Message))
            return Whole
        except ValueError as e:
            print(f"Type error: {e}")

def decimal(Message):
    while True:
        try:
            Decimal = float(input(Message))
            return Decimal
        except ValueError as e:
            print(f"Type error: {e}")

def Add_Products(data):
    load_data(data)

    while True:
        separador()
        Amount = whole("Ingrese la cantidad de productos que desea agregar: ")

        for _ in range(Amount):
            Name = input("\nIngrese el nombre del producto: ").strip()
            Amount1 = whole("Ingrese la cantidad de productos: ")
            unit_price = decimal("Ingrese el precio unitario: ")
            Total = Amount1*unit_price
            nuevo = {
                "Producto": Name,
                "Cantidad": Amount1,
                "Precio_Unit": unit_price,
                "Total": Total
            }

            Products.append(nuevo)
        print("Productos almacenados correctamente.")
        save_data(data)
        Continue = input("¿Desea agregar otro producto? (s/n): ").lower()
        if Continue != 's':
            break

def Look_inventary(data):
    load_data(data)
    print("\n" + "="*65)
    print(f"{'Producto':<15} | {'Cant':<6} | {'Unitario':<10} | {'Total':<12}")
    print("-" * 65)
    total_general = 0
    for p in Products:
        nombre = p["Producto"]
        cant = p["Cantidad"]
        unit = p["Precio_Unit"]
        total = p["Total"]
        
        total_general += total
        print(f"{nombre:<15} | {cant:<6} | {unit:<10.2f} | {total:<12.2f}")
    print("-" * 65)
    print(f"{'TOTAL GENERAL:':>36} $ {total_general:>12.2f}")
    print("="*65 + "\n")