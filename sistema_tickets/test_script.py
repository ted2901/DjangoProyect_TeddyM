import os
import django
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_tickets.settings')
django.setup()

from tickets.models import Cliente, Tecnico, Servicio, Ticket

# Setup base records
cliente = Cliente.objects.create(nombre='Test', email='test@test.com')
servicio = Servicio.objects.create(nombre_servicio='Reparacion')
tecnico = Tecnico.objects.create(nombre='Perez', especialidad='Generico')

# Test 1: Close without technician
t1 = Ticket(titulo='Test 1', descripcion='...', cliente=cliente, servicio=servicio, estado='Cerrado')
try:
    t1.clean()
    print("FAIL 1: No ValidationError raised for missing technician.")
except ValidationError as e:
    print(f"PASS 1: Captured error correctly: {e.message_dict}")

# Test 2: Close date before create date
t2 = Ticket.objects.create(titulo='Test 2', descripcion='...', cliente=cliente, servicio=servicio)
t2.fecha_cierre = timezone.now() - timedelta(days=2)
try:
    t2.clean()
    print("FAIL 2: No ValidationError raised for invalid date.")
except ValidationError as e:
    print(f"PASS 2: Captured error correctly: {e.message_dict}")

print("Test script completed successfully.")
