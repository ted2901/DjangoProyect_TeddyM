from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Cliente, Tecnico, Servicio, Ticket
from .serializers import ClienteSerializer, TecnicoSerializer, ServicioSerializer, TicketSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class TecnicoViewSet(viewsets.ModelViewSet):
    queryset = Tecnico.objects.all()
    serializer_class = TecnicoSerializer

class ServicioViewSet(viewsets.ModelViewSet):
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer

    # Custom API 1: Tickets pendientes
    @action(detail=False, methods=['get'])
    def pendientes(self, request):
        tickets_pendientes = Ticket.objects.exclude(estado='Cerrado')
        serializer = self.get_serializer(tickets_pendientes, many=True)
        return Response(serializer.data)

    # Custom API 2: Tickets por técnico
    @action(detail=False, methods=['get'], url_path='por-tecnico/(?P<tecnico_id>[^/.]+)')
    def por_tecnico(self, request, tecnico_id=None):
        tickets_tecnico = Ticket.objects.filter(tecnico_asignado_id=tecnico_id)
        serializer = self.get_serializer(tickets_tecnico, many=True)
        return Response(serializer.data)
