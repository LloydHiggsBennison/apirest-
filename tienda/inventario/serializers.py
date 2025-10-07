from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id','nombre', 'precio', 'stock', 'creado_en']


    def validar_precio(self, valor):
        if valor <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0")
        return valor

