import pytest
from users.models import Usuario
from .models import ArchivoCarga
from rest_framework.test import APIClient
from django.urls import reverse

@pytest.mark.django_db
def test_subida_archivo():
    client = APIClient()
    usuario = Usuario.objects.create_user(username="testuser", password="testpass")
    client.force_authenticate(usuario)

    url = reverse('archivo-list')
    # No se prueba un archivo real aquí por simplicidad
    response = client.post(url, {}, format='multipart')
    assert response.status_code == 400  # No se envió archivo
