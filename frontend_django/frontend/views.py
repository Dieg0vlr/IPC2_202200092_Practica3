from django.shortcuts import render
import requests

# Create your views here.

API_URL = "http://127.0.0.1:5000/productos"

def lista_productos(request):
    try:
        response = requests.get(API_URL)
        productos = response.json()
    except:
        productos = []
    return render(request, 'frontend/lista_productos.html', {'productos': productos})
