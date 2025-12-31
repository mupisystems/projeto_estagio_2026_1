import csv
import json
from datetime import timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from .models import Mensagem
from .forms import ModernLoginForm

# ÁREA PÚBLICA & AUTENTICAÇÃO

def landpage(request):
    if request.method == "POST":
        Mensagem.objects.create(
            nome=request.POST.get('nome'),
            email=request.POST.get('email'),
            assunto=request.POST.get('assunto'),
            mensagem=request.POST.get('mensagem')
        )
        messages.success(request, 'Mensagem enviada com sucesso!')
        return redirect('landpage')

    return render(request, 'landpage.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('painel')

    if request.method == 'POST':
        form = ModernLoginForm(request, data=request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data.get('username'),
                password=form.cleaned_data.get('password')
            )
            if user is not None:
                login(request, user)
                if not form.cleaned_data.get('remember_me'):
                    request.session.set_expiry(0)
                
                next_url = request.GET.get('next')
                return redirect(next_url) if next_url else redirect('painel')
            else:
                messages.error(request, "Usuário ou senha inválidos.")
        else:
            messages.error(request, "Dados inválidos.")
    else:
        form = ModernLoginForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('landpage')


# PAINEL ADMINISTRATIVO

@login_required
def painel(request):
    mensagens = Mensagem.objects.all().order_by('-data_envio')
    
    # Estatísticas
    hoje = timezone.localdate()
    inicio_semana = hoje - timedelta(days=hoje.weekday())
    
    stats = {
        'total': Mensagem.objects.count(),
        'nao_lidas': Mensagem.objects.filter(status='nao_lida').count(),
        'esta_semana': Mensagem.objects.filter(data_envio__date__gte=inicio_semana).count(),
        'hoje': Mensagem.objects.filter(data_envio__date=hoje).count()
    }

    # Filtros
    status_filter = request.GET.get('status')
    periodo_filter = request.GET.get('periodo')
    termo_busca = request.GET.get('busca')

    if status_filter:
        mensagens = mensagens.filter(status=status_filter)
    else:
        mensagens = mensagens.exclude(status='arquivada')

    if periodo_filter == 'hoje':
        mensagens = mensagens.filter(data_envio__date=hoje)
    elif periodo_filter == 'semana':
        mensagens = mensagens.filter(data_envio__date__gte=inicio_semana)

    if termo_busca:
        mensagens = mensagens.filter(
            Q(nome__icontains=termo_busca) | 
            Q(email__icontains=termo_busca) |
            Q(mensagem__icontains=termo_busca) |
            Q(assunto__icontains=termo_busca)
        )

    # Paginação
    paginator = Paginator(mensagens, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'page_obj': page_obj,
        'termo_busca': termo_busca,
        'status_filter': status_filter,
        'periodo_filter': periodo_filter,
        **stats
    }
    return render(request, 'painel.html', context)


@login_required
def dashboard(request):
    # Gráfico (Últimos 7 dias)
    datas = []
    contagem = []
    hoje = timezone.localdate()
    
    for i in range(6, -1, -1): 
        dia = hoje - timedelta(days=i)
        datas.append(dia.strftime('%d/%m'))
        contagem.append(Mensagem.objects.filter(data_envio__date=dia).count())

    context = {
        'total': Mensagem.objects.count(),
        'grafico_labels': json.dumps(datas),
        'grafico_data': json.dumps(contagem),
    }
    return render(request, 'dashboard.html', context)


@login_required
def configuracoes(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Senha alterada com sucesso!')
            return redirect('configuracoes')
        messages.error(request, 'Corrija os erros abaixo.')
    else:
        form = PasswordChangeForm(request.user)
        
    return render(request, 'configuracoes.html', {'form': form})


# API & AJAX (Ações do Painel)

@login_required
def api_obter_mensagem(request, id):
    msg = get_object_or_404(Mensagem, id=id)
    
    if msg.status == 'nao_lida':
        msg.status = 'lida'
        msg.lida_em = timezone.now()
        msg.save()

    data = {
        'id': msg.id,
        'nome': msg.nome,
        'email': msg.email,
        'telefone': msg.telefone,
        'assunto': msg.assunto,
        'mensagem': msg.mensagem,
        'data_envio': msg.data_envio.strftime('%d/%m/%Y às %H:%M'),
        'status': msg.status,
        'status_display': msg.get_status_display(),
        'lida_em': msg.lida_em.strftime('%d/%m/%Y %H:%M') if msg.lida_em else None,
        'respondida_em': msg.respondida_em.strftime('%d/%m/%Y %H:%M') if msg.respondida_em else None,
    }
    return JsonResponse(data)


@login_required
def editar_mensagem_ajax(request, id):
    if request.method == 'POST':
        msg = get_object_or_404(Mensagem, id=id)
        msg.nome = request.POST.get('nome')
        msg.email = request.POST.get('email')
        msg.telefone = request.POST.get('telefone')
        msg.assunto = request.POST.get('assunto')
        msg.mensagem = request.POST.get('mensagem')
        
        novo_status = request.POST.get('status')
        if novo_status == 'respondida' and msg.status != 'respondida':
            msg.respondida_em = timezone.now()
        
        msg.status = novo_status
        msg.save()
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False}, status=400)


@login_required
def deletar_mensagem_ajax(request, id):
    if request.method == 'POST':
        get_object_or_404(Mensagem, id=id).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=400)


@login_required
def acao_lote(request):
    if request.method == 'POST':
        acao = request.POST.get('acao')
        ids = request.POST.getlist('ids[]')
        
        if not ids or not acao:
            return JsonResponse({'success': False, 'error': 'Dados inválidos'}, status=400)

        qs = Mensagem.objects.filter(id__in=ids)
        
        if acao == 'marcar_lidas':
            qs.update(status='lida', lida_em=timezone.now())
        elif acao == 'marcar_respondidas':
            qs.update(status='respondida', respondida_em=timezone.now())
        elif acao == 'excluir':
            qs.delete()
        elif acao == 'exportar_selecionadas':
            return _gerar_csv(qs, 'mensagens_selecionadas.csv')

        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False}, status=400)


@login_required
def exportar_csv(request):
    mensagens = Mensagem.objects.all().order_by('-data_envio')
    return _gerar_csv(mensagens, 'todas_mensagens.csv')


# FUNÇÕES AUXILIARES (Helpers)


def _gerar_csv(queryset, filename):
   
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    response.write(u'\ufeff'.encode('utf8')) 

    writer = csv.writer(response)
    writer.writerow(['ID', 'Nome', 'Email', 'Telefone', 'Status', 'Mensagem', 'Data Envio'])

    for msg in queryset:
        writer.writerow([
            msg.id, 
            msg.nome, 
            msg.email, 
            msg.telefone, 
            msg.get_status_display(), 
            msg.mensagem, 
            msg.data_envio.strftime('%d/%m/%Y %H:%M')
        ])
    return response