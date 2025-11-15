from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import CalificacionViewSet

router = DefaultRouter()
router.register(r'calificaciones', CalificacionViewSet, basename='calificacion')

urlpatterns = [
    path('api/', include(router.urls)),
]
