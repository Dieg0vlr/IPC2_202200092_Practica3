from django.shortcuts import render
import requests
from django.shortcuts import render, redirect


# Create your views here.

API_URL = "http://127.0.0.1:5000/productos"

def lista_productos(request):
    try:
        response = requests.get(API_URL)
        productos = response.json()
    except Exception as e:
        productos = []
        print("Error al conectar con Flask:", e)
    return render(request, 'frontend/lista_productos.html', {'productos': productos})

def crear_producto(request):
    if request.method == 'POST':
        data = {
            "nombre": request.POST.get('nombre'),
            "categoria": request.POST.get('categoria'),
            "descripcion": request.POST.get('descripcion'),
            "precio": float(request.POST.get('precio')),
            "stock": int(request.POST.get('stock')),
            "vencimiento": request.POST.get('vencimiento')
        }
        try:
            requests.post(API_URL, json=data)
        except Exception as e:
            print("Error al crear producto:", e)
        return redirect('/')
    return render(request, 'frontend/crear_producto.html')



def editar_producto(request, id):
    url = f"http://127.0.0.1:5000/productos/{id}"

    producto = {} # obtener datos del producto
    try:
        r = requests.get(url)
        if r.status_code == 200:
            producto = r.json()
    except Exception as e:
        print("Error al obtener producto:", e)

    # actualiza
    if request.method == 'POST':
        data = {
            "nombre": request.POST.get('nombre'),
            "categoria": request.POST.get('categoria'),
            "descripcion": request.POST.get('descripcion'),
            "precio": float(request.POST.get('precio')),
            "stock": int(request.POST.get('stock')),
            "vencimiento": request.POST.get('vencimiento')
        }
        try:
            requests.put(url, json=data)
        except Exception as e:
            print("Error al actualizar producto:", e)
        return redirect('/')

    return render(request, 'frontend/editar_producto.html', {'producto': producto})


def eliminar_producto(request, id):
    url = f"http://127.0.0.1:5000/productos/{id}"
    try:
        requests.delete(url)
    except Exception as e:
        print("Error al eliminar producto:", e)
    return redirect('/')
