from django.contrib import admin
from .models import Cliente, Tecnico, Servicio, Ticket

admin.site.register(Cliente)
admin.site.register(Tecnico)
admin.site.register(Servicio)
admin.site.register(Ticket)
