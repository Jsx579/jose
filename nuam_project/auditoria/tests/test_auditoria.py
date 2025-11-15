import pytest
from users.models import Usuario
from .models import Log

@pytest.mark.django_db
def test_crear_log():
    usuario = Usuario.objects.create_user(username='testuser', password='testpass')
    log = Log.objects.create(usuario=usuario, accion='Prueba', detalle_cambio='Detalle de prueba log')
    assert log.id is not None
    assert log.accion == 'Prueba'
