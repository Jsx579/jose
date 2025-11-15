from django.db import models
from django.conf import settings

class Log(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    accion = models.CharField(max_length=50)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    detalle_cambio = models.TextField()

    class Meta:
        ordering = ['-fecha_hora']

    def __str__(self):
        return f"Log {self.id} - {self.usuario.username} - {self.accion}"
