import json
import os

ARCHIVO_JSON = 'inventario.json'

def cargar_productos():
    if not os.path.exists(ARCHIVO_JSON):
        return []
    try:
        with open(ARCHIVO_JSON, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_productos(productos):
    with open(ARCHIVO_JSON, 'w', encoding='utf-8') as archivo:
        json.dump(productos, archivo, indent=4, ensure_ascii=False)

def obtener_siguiente_id():
    productos = cargar_productos()
    if not productos:
        return 1
    return max(producto['id'] for producto in productos) + 1

def buscar_producto_por_id(id_producto):
    productos = cargar_productos()
    for producto in productos:
        if producto['id'] == id_producto:
            return producto, productos
    return None, productos