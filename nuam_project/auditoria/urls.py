from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import LogViewSet

router = DefaultRouter()
router.register(r'logs', LogViewSet, basename='log')

urlpatterns = [
    path('api/', include(router.urls)),
]
