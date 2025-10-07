from django.shortcuts import render
from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer
# Create your views here.

# aqui en views vamos a exponer las rutas (endpoitns.)
# Get /api/productos
# POST /api/productos
# GET /api/productos/{id}
# PUT /api/productos/{id}
# Delete /api/productos/{id}




# Viewsets mapea metodos http a acciones en un recurso (get, post, put, delete)

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all().order_by('-creado_en')
    serializer_class = ProductoSerializer

