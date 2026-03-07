import json
Products = [

]
def Read_Json(Name_archivo):
    with open(Name_archivo,"r") as file:
        date = json.load(file)
        return date
    
def Write_Json(Name_archivo,contenido):
    with open(Name_archivo,"w") as file:
        date = json.dumps(Name_archivo,contenido,ensure_ascii=False)
        return date
    
def load_data(Name_archivo):
    Products.clear()
    Products.extend(Read_Json(Name_archivo))
    return Products

def save_data(Name_archivo):
    Write_Json(Name_archivo,Products)