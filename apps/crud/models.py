from operator import add
from pickle import TRUE
from django.db import models

# Create your models here.


class Tarea(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=TRUE)
    is_created = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

class Meta(models.Model):
    ordering = ['created']

def __str__(self):
    return self.titulo
    