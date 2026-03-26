from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, TecnicoViewSet, ServicioViewSet, TicketViewSet

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet)
router.register(r'tecnicos', TecnicoViewSet)
router.register(r'servicios', ServicioViewSet)
router.register(r'tickets', TicketViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
