from django.shortcuts import render
from .models import Notificacion

def notificaciones_list(request):
    notificaciones = Notificacion.objects.filter(usuario=request.user)
    return render(request, 'notificaciones/list.html', {'notificaciones': notificaciones})
