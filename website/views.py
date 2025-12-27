from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Mensagem

def landpage(request):
    return render(request, "website/landpage.html")

@login_required(login_url = 'login')
def painel_mensagens(request):
    mensagens = Mensagem.objects.all().order_by('-data_envio')
    return render(request, 'website/painel.html', {'mensagens': mensagens})