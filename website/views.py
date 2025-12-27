from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.conf import settings
from .forms import MensagemForm
from .models import Mensagem


def landpage(request):
    if request.method == 'POST':
        form = MensagemForm(request.POST)

        if form.is_valid():
            form.save()

            nome = form.cleaned_data['nome']
            email_cliente = form.cleaned_data['email']
            mensagem_cliente = form.cleaned_data['texto']

            assunto = f"Recebemos sua mensagem, {nome}!"
            conteudo = f"""
            Olá, {nome}!

            Obrigado pelo contato com a SYSTEM GYM.
            Recebemos sua dúvida: "{mensagem_cliente}"

            Nossa equipe responderá em breve.
            """
            try:
                send_mail(assunto,
                          conteudo,
                          settings.EMAIL_HOST_USER,
                          [email_cliente],
                          fail_silently=False,
                          )
            except Exception as e:
                print(f"Erro ao enviar email: {e}")

            #feedback visual
            messages.success(request, 'MISSÃO CUMPRIDA! Sua mensagem foi enviada com sucesso.')

            form = MensagemForm()
    else:
        form = MensagemForm()
    return render(request, "website/landpage.html", {'form': form})


@login_required(login_url='login')
def painel_mensagens(request):
    lista_mensagens = Mensagem.objects.all().order_by('-data_envio')
    paginator = Paginator(lista_mensagens, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'website/painel.html', {'mensagens': page_obj})

@login_required(login_url='login')
def marcar_respondido(request, id):
    mensagem = get_object_or_404(Mensagem, id=id)
    mensagem.respondido = True
    mensagem.save()
    return redirect('painel')