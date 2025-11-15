from django.shortcuts import render
from .models import Calificacion

def calificaciones_list(request):
    calificaciones = Calificacion.objects.all()
    return render(request, 'calificaciones/index.html', {'calificaciones': calificaciones})
