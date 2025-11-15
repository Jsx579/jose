from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import ArchivoCargaViewSet

router = DefaultRouter()
router.register(r'archivos', ArchivoCargaViewSet, basename='archivo')

urlpatterns = [
    path('api/', include(router.urls)),
]
