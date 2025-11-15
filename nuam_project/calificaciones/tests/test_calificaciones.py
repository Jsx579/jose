import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from users.models import Usuario
from .models import Calificacion

@pytest.mark.django_db
def test_carga_masiva_calificaciones():
    client = APIClient()
    usuario = Usuario.objects.create_user(username="testuser", password="testpass")
    client.force_authenticate(user=usuario)

    url = reverse('calificacion-carga_masiva')
    csv_content = "emisor,anio,monto,estado\nEmpresaX,2023,1000.5,pendiente"
    
    response = client.post(url, {'file': ('test.csv', csv_content, 'text/csv')}, format='multipart')
    assert response.status_code == 200
    assert Calificacion.objects.count() == 1
