from django.db import models

class Medico(models.Model):
    nome = models.CharField(max_length=150)
    crm = models.CharField(max_length=20, unique=True)
    especialidade = models.CharField(max_length=100)

    def __str__(self):
        return (self.nome)
# Create your models here.
