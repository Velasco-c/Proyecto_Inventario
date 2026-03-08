from utilities import menu_Principal
from Fuctions import Add_Products,Look_inventary,update_amount
data = "Products.json"
while True:
    op = menu_Principal()
    if op == 6:
        print("Saliendo....... ")
        break
    elif op == 1:
        Add_Products(data)
    elif op == 2:
        Look_inventary(data)
    elif op == 3:
        update_amount(data)
    elif op == 4:
        pass
    elif op == 5:
        pass
    else:
        print("Opcion no valida")