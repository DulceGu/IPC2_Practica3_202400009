from django.shortcuts import render

import requests
from django.shortcuts import render, redirect
from django.http import JsonResponse

# URL base de la API Flask
API_URL = 'http://127.0.0.1:5000/productos'

def lista_productos(request):
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            productos = response.json()
        else:
            productos = []
    except requests.RequestException:
        productos = []
    
    return render(request, 'lista_productos.html', {'productos': productos})

def crear_producto(request):
    if request.method == 'POST':
        datos = {
            'nombre': request.POST.get('nombre'),
            'categoria': request.POST.get('categoria'),
            'descripcion': request.POST.get('descripcion'),
            'precio': float(request.POST.get('precio', 0)),
            'cantidad_stock': int(request.POST.get('cantidad_stock', 0)),
            'fecha_vencimiento': request.POST.get('fecha_vencimiento') or None
        }
        
        try:
            response = requests.post(API_URL, json=datos)
            if response.status_code == 201:
                return redirect('lista_productos')
        except requests.RequestException:
            pass
    
    return render(request, 'formulario_producto.html')

def editar_producto(request, id_producto):
    if request.method == 'POST':
        datos = {
            'nombre': request.POST.get('nombre'),
            'categoria': request.POST.get('categoria'),
            'descripcion': request.POST.get('descripcion'),
            'precio': float(request.POST.get('precio', 0)),
            'cantidad_stock': int(request.POST.get('cantidad_stock', 0)),
            'fecha_vencimiento': request.POST.get('fecha_vencimiento') or None
        }
        
        try:
            response = requests.put(f'{API_URL}/{id_producto}', json=datos)
            if response.status_code == 200:
                return redirect('lista_productos')
        except requests.RequestException:
            pass
    else:
        try:
            response = requests.get(f'{API_URL}/{id_producto}')
            if response.status_code == 200:
                producto = response.json()
                return render(request, 'formulario_producto.html', {'producto': producto})
        except requests.RequestException:
            pass
    
    return redirect('lista_productos')

def eliminar_producto(request, id_producto):
    try:
        response = requests.delete(f'{API_URL}/{id_producto}')
    except requests.RequestException:
        pass
    
    return redirect('lista_productos')
