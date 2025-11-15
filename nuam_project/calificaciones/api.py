from rest_framework import viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Calificacion
from .serializers import CalificacionSerializer
import csv
from io import StringIO

class CalificacionViewSet(viewsets.ModelViewSet):
    queryset = Calificacion.objects.all()
    serializer_class = CalificacionSerializer

    @action(detail=False, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def carga_masiva(self, request):
        file = request.FILES.get('file')
        if not file:
            return Response({"error": "No file provided"}, status=400)

        csv_file = StringIO(file.read().decode())
        reader = csv.DictReader(csv_file)
        for row in reader:
            Calificacion.objects.create(
                usuario=request.user,
                emisor=row.get('emisor', ''),
                anio=int(row.get('anio', 0)),
                monto=float(row.get('monto', 0)),
                estado=row.get('estado', 'pendiente')
            )
        return Response({"message": "Carga masiva completa"})
