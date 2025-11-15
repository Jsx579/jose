from rest_framework import viewsets, status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import ArchivoCarga
from .serializers import ArchivoCargaSerializer

class ArchivoCargaViewSet(viewsets.ModelViewSet):
    queryset = ArchivoCarga.objects.all()
    serializer_class = ArchivoCargaSerializer
    parser_classes = [MultiPartParser, FormParser]

    def create(self, request, *args, **kwargs):
        archivo = request.FILES.get('archivo')
        if not archivo:
            return Response({'error': 'Archivo no proporcionado'}, status=status.HTTP_400_BAD_REQUEST)

        obj = ArchivoCarga.objects.create(
            cargado_por=request.user,
            nombre=archivo.name,
            estado='procesando'
        )
        # Aquí se incorporaría el procesamiento del archivo para cargar las calificaciones masivamente
        # Lógica de parsing y creación de registros desde archivo

        obj.estado = 'completado'
        obj.save()

        serializer = self.get_serializer(obj)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
