from django.db import models

# Create your models here.
class Producto(models.Model):
    nombre = models.CharField(max_length=100, unique = True, default='')
    precio = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)
    creado_en = models.DateTimeField(default='2025-01-01')

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

    