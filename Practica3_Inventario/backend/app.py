from flask import Flask, request, jsonify
from productos import cargar_productos, guardar_productos, obtener_siguiente_id, buscar_producto_por_id

app = Flask(__name__)

# Endpoint para obtener todos los productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    productos = cargar_productos()
    return jsonify(productos)

# Endpoint para obtener un producto por ID
@app.route('/productos/<int:id_producto>', methods=['GET'])
def obtener_producto(id_producto):
    producto, _ = buscar_producto_por_id(id_producto)
    if producto:
        return jsonify(producto)
    return jsonify({'error': 'Producto no encontrado'}), 404

# Endpoint para crear un nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    datos = request.get_json()
    
    # Validar campos requeridos
    campos_requeridos = ['nombre', 'categoria', 'descripcion', 'precio', 'cantidad_stock']
    for campo in campos_requeridos:
        if campo not in datos:
            return jsonify({'error': f'Falta el campo: {campo}'}), 400
    
    # Crear nuevo producto
    nuevo_producto = {
        'id': obtener_siguiente_id(),
        'nombre': datos['nombre'],
        'categoria': datos['categoria'],
        'descripcion': datos['descripcion'],
        'precio': float(datos['precio']),
        'cantidad_stock': int(datos['cantidad_stock']),
        'fecha_vencimiento': datos.get('fecha_vencimiento', None)
    }
    
    productos = cargar_productos()
    productos.append(nuevo_producto)
    guardar_productos(productos)
    
    return jsonify(nuevo_producto), 201

# Endpoint para actualizar un producto
@app.route('/productos/<int:id_producto>', methods=['PUT'])
def actualizar_producto(id_producto):
    producto, productos = buscar_producto_por_id(id_producto)
    if not producto:
        return jsonify({'error': 'Producto no encontrado'}), 404
    
    datos = request.get_json()
    
    # Actualizar campos permitidos
    campos_permitidos = ['nombre', 'categoria', 'descripcion', 'precio', 'cantidad_stock', 'fecha_vencimiento']
    for campo in campos_permitidos:
        if campo in datos:
            if campo in ['precio', 'cantidad_stock']:
                producto[campo] = type(producto[campo])(datos[campo])
            else:
                producto[campo] = datos[campo]
    
    guardar_productos(productos)
    return jsonify(producto)

# Endpoint para eliminar un producto
@app.route('/productos/<int:id_producto>', methods=['DELETE'])
def eliminar_producto(id_producto):
    producto, productos = buscar_producto_por_id(id_producto)
    if not producto:
        return jsonify({'error': 'Producto no encontrado'}), 404
    
    productos = [p for p in productos if p['id'] != id_producto]
    guardar_productos(productos)
    
    return jsonify({'mensaje': 'Producto eliminado correctamente'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)