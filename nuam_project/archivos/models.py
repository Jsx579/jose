from django.db import models
from django.conf import settings

class ArchivoCarga(models.Model):
    cargado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    fecha_carga = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, default='pendiente')

    def __str__(self):
        return f"Archivo {self.nombre} subido por {self.cargado_por.username}"
