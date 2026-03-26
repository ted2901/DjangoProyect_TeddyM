from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Tecnico(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Servicio(models.Model):
    nombre_servicio = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre_servicio

class Ticket(models.Model):
    ESTADOS = [
        ('Abierto', 'Abierto'),
        ('En Progreso', 'En Progreso'),
        ('Cerrado', 'Cerrado'),
    ]

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='tickets')
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE, related_name='tickets')
    tecnico_asignado = models.ForeignKey(Tecnico, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Abierto')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_cierre = models.DateTimeField(null=True, blank=True)

    def clean(self):
        super().clean()
        
        # Validación 1: No cerrar ticket sin técnico asignado
        if self.estado == 'Cerrado' and self.tecnico_asignado is None:
            raise ValidationError({'tecnico_asignado': 'No se puede cerrar un ticket sin asignar un técnico.'})
        
        # Validación 2: Validar que fecha_cierre >= fecha_creacion
        if self.fecha_cierre:
            creacion = self.fecha_creacion or timezone.now()
            if self.fecha_cierre < creacion:
                raise ValidationError({'fecha_cierre': 'La fecha de cierre no puede ser anterior a la fecha de creación.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.titulo} - {self.estado}'
