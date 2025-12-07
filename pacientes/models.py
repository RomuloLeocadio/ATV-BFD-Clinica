from django.db import models

class Paciente(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=20, unique=True)

    def __str_(self):
        return (self.nome)
# Create your models here.
