from django import forms
from .models import Mensagem

#Classe que herda de ModelForm
#construcao automatica do html
#valida informacoes
#salva diretamente com apenas o form.save() na view
class MensagemForm(forms.ModelForm):
    class Meta:
        model = Mensagem
        fields = ['nome', 'email', 'texto']