import json
Products = [

]
def Read_Json(Name_archivo):
    try:
        with open(Name_archivo,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def Write_Json(Name_archivo,contenido):
    with open(Name_archivo,"w") as file:
        json.dump(contenido, file, ensure_ascii=False, indent=4)
    
def load_data(Name_archivo):
    Products.clear()
    Products.extend(Read_Json(Name_archivo))
    return Products

def save_data(Name_archivo):
    Write_Json(Name_archivo,Products)