from django.contrib import admin
from .models import Mensagem

#cria interface de gerenciamento nativa do django
@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'data_envio', 'respondido')

    list_filter = ('respondido', 'data_envio')

    search_fields = ('nome', 'email', 'texto')

    list_per_page = 20