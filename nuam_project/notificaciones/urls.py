from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import NotificacionViewSet

router = DefaultRouter()
router.register(r'notificaciones', NotificacionViewSet, basename='notificacion')

urlpatterns = [
    path('api/', include(router.urls)),
]
