from django.contrib import admin
from django.urls import path
from website import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Área Pública e Autenticação
    path('', views.landpage, name='landpage'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Área do Painel
    path('painel/', views.painel, name='painel'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('configuracoes/', views.configuracoes, name='configuracoes'),
    path('exportar-csv/', views.exportar_csv, name='exportar_csv'),

    # Endpoints API / AJAX (Modais e Ações)
    path('api/mensagem/<int:id>/', views.api_obter_mensagem, name='api_mensagem'),
    path('painel/editar/<int:id>/', views.editar_mensagem_ajax, name='editar_mensagem_ajax'),
    path('painel/deletar/<int:id>/', views.deletar_mensagem_ajax, name='deletar_mensagem_ajax'),
    path('painel/acao-lote/', views.acao_lote, name='acao_lote'),
]