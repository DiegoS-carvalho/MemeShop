from uuid import uuid4
from django.db import models
from django.db.models import Model
from django.contrib.auth.models import AbstractUser # Importa o modelo de usuário padrão do Django

class CustomUser(AbstractUser):
  cpf = models.CharField(max_length=11, unique=True, help_text="CPF inválido")

  def __str__(self):
    return str(self.username)

class Categoria(models.Model):
  id = models.AutoField(primary_key=True, editable=False, unique=True)
  nome = models.CharField(max_length=255, unique=True)

  def __str__(self):
    return str(self.nome)
  
class Produto(models.Model):
  id = models.UUIDField(primary_key=True, default= uuid4, editable=False)
  nome = models.CharField(max_length=255)
  descricao = models.TextField()
  preco = models.DecimalField(max_digits=10, decimal_places=2)
  autor = models.TextField()
  imagem = models.ImageField(upload_to='produtos/img')
  categoria = models.ManyToManyField(Categoria)
  def __str__(self):
    return str(self.nome)
