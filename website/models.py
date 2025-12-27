from django.db import models


class Mensagem(models.Model):
    nome = models.CharField(max_length=200)
    email = models.EmailField()
    texto = models.TextField()
    data_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
