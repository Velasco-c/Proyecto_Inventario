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
        total = cant * unit
        total_general += total
        print(f"{nombre:<15} | {cant:<6} | {unit:<10.2f} | {total:<12.2f}")
    print("-" * 65)
    print(f"{'TOTAL GENERAL:':>36} $ {total_general:>12.2f}")
    print("="*65 + "\n")
    if not Products:
        print("No hay productos en el inventario")
    return

def update_amount(data):
    load_data(data)
    name_Verificate = input("Ingrese el nombre del producto que desea editar la cantidad: ").strip()
    for p in Products:
        if p.get("Producto").lower() == name_Verificate.lower():
            print("\n" + "="*40)
            print(f"{'Producto':<15} | {'Cant':<10}")
            print("-"*40)
            print(f"{p['Producto']:<15} | {p['Cantidad']:<10}")
            print("="*40 + "\n")
            New_Amount = whole("Ingrese la nueva cantidad: ")
            p["Cantidad"] = New_Amount
            save_data(data)
            print("Cantidad actualizada correctamente")
            return
    print("No existe ningún producto con ese nombre")
    
def Delete(data):
    load_data(data)
    name = input("Ingrese el nombre del producto a eliminar: ").strip().lower()
    for p in Products:
        if p.get("Producto").lower() == name:
            Products.remove(p)
            save_data(data)
            print("Producto eliminado correctamente")
            return
    print("Producto no encontrado")