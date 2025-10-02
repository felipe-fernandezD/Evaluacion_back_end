from django.db import models
from django.urls import reverse
# Create your models here.

class Tarea(models.Model):
    titulo = models.CharField(max_length=120)
    descripcion = models.TextField()
    prioridad = models.PositiveIntegerField(default=3)
    vigente = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_limite = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.titulo} (prio {self.prioridad})"
    
    def get_absolute_url(self):
        return reverse('tareas:tarea_detail', kwargs={'pk': self.pk})