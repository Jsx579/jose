from django.db import models
from django.conf import settings

class Calificacion(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    emisor = models.CharField(max_length=50)
    anio = models.IntegerField()
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(max_length=20)
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Calificacion {self.id} - {self.usuario}"
