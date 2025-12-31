from django.contrib import admin
from .models import Mensagem

class MensagemAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'data_envio')
    search_fields = ('nome', 'email')

admin.site.register(Mensagem, MensagemAdmin)