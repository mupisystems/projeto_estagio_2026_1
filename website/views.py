from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .models import Mensagem

def landpage(request):
    return render(request, "website/landpage.html")

@login_required(login_url = 'login')
def painel_mensagens(request):
    lista_mensagens = Mensagem.objects.all().order_by('-data_envio')
    paginator = Paginator(lista_mensagens, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'website/painel.html', {'mensagens': page_obj})

#funcao que recebe o id, busca no db e inverte o status
def marcar_respondido(request, id):
    mensagem = get_object_or_404(Mensagem, id = id)
    mensagem.respondido = True
    mensagem.save()
    return redirect('painel')