from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)
DATA_FILE = "inventario.json"

# leer y escribir Json
def cargar_datos():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def guardar_datos(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# --- ENDPOINTS ---

@app.route('/productos', methods=['GET'])
def obtener_productos():
    productos = cargar_datos()
    return jsonify(productos), 200


# Crear nuevo producto
@app.route('/productos', methods=['POST'])
def crear_producto():
    productos = cargar_datos()
    nuevo = request.json
    nuevo["id"] = len(productos) + 1
    productos.append(nuevo)
    guardar_datos(productos)
    return jsonify({"mensaje": "Producto agregado correctamente"}), 201


# GET id de productos
@app.route('/productos/<int:pid>', methods=['GET'])
def obtener_producto(pid):
    productos = cargar_datos()
    for p in productos:
        if p["id"] == pid:
            return jsonify(p), 200
    return jsonify({"error": "Producto no encontrado"}), 404


# PUT de id de productos
@app.route('/productos/<int:pid>', methods=['PUT'])
def actualizar_producto(pid):
    productos = cargar_datos()
    data = request.json
    for p in productos:
        if p["id"] == pid:
            p.update(data)
            guardar_datos(productos)
            return jsonify({"mensaje": "Producto actualizado"}), 200
    return jsonify({"error": "Producto no encontrado"}), 404


# DELETE de id de productos
@app.route('/productos/<int:pid>', methods=['DELETE'])
def eliminar_producto(pid):
    productos = cargar_datos()
    productos_filtrados = [p for p in productos if p["id"] != pid]
    if len(productos) == len(productos_filtrados):
        return jsonify({"error": "Producto no encontrado"}), 404
    guardar_datos(productos_filtrados)
    return jsonify({"mensaje": "Producto eliminado"}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)
