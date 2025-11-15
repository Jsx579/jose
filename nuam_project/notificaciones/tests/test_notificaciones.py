import pytest
from users.models import Usuario
from .models import Notificacion

@pytest.mark.django_db
def test_crear_notificacion():
    usuario = Usuario.objects.create_user(username="testuser", password="testpass")
    notificacion = Notificacion.objects.create(
        usuario=usuario,
        tipo='info',
        mensaje='Prueba de notificación'
    )
    assert notificacion.id is not None
    assert notificacion.leida is False
