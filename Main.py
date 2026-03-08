from utilities import menu_Principal
from Fuctions import Add_Products,Look_inventary,update_amount,Delete
data = "Products.json"
while True:
    op = menu_Principal()
    if op == 5:
        print("Saliendo....... ")
        break
    elif op == 1:
        Add_Products(data)
    elif op == 2:
        Look_inventary(data)
    elif op == 3:
        update_amount(data)
    elif op == 4:
        Delete(data)
    else:
        print("Opcion no valida")