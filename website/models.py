from django.db import models

class Mensagem(models.Model):
    # Opções de Status
    STATUS_CHOICES = [
        ('nao_lida', 'Não Lida'),
        ('lida', 'Lida'),
        ('respondida', 'Respondida'),
        ('arquivada', 'Arquivada'),
    ]

    # Informações de Contato
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20, blank=True, null=True)

    # Conteúdo da Mensagem
    assunto = models.CharField(max_length=200, blank=True, null=True)
    mensagem = models.TextField()

    # Controle e Auditoria
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='nao_lida')
    data_envio = models.DateTimeField(auto_now_add=True)
    lida_em = models.DateTimeField(null=True, blank=True)
    respondida_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Mensagem'
        verbose_name_plural = 'Mensagens'
        ordering = ['-data_envio']

    def __str__(self):
        return f"{self.nome} - {self.get_status_display()}"