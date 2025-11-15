from rest_framework import serializers
from .models import ArchivoCarga

class ArchivoCargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchivoCarga
        fields = '__all__'
