<div align="center">
  <img src="website/static/img/fav_icon.svg" alt="Tork Bell Logo" width="100"/>
  <h1>Tork Bell</h1>
  <p><strong>Soluções Digitais - Landing Page + Dashboard Administrativo</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="TailwindCSS" />
    <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
    <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chart.js&logoColor=white" alt="Chart.js" />
  </p>
</div>

<br />

Projeto desenvolvido como teste técnico para a **Mupi Systems**. Trata-se de uma aplicação web para a agência ficticia **Tork Bell**, composta por uma landpage moderna para captação de leads e um painel administrativo protegido para gestão de contatos e métricas.

---

## ✨ Visão Geral

O projeto foca em uma experiência fluida tanto para o cliente quanto para o administrador, utilizando carregamento dinâmico de dados sem recarregar a página.

- **Fluxo do Visitante:** Acessa a landpage → navega pelas seções (com smooth scroll) → envia contato pelo formulário.
- **Fluxo do Admin:** Login seguro → visualiza dashboard com gráficos → gerencia mensagens (CRUD via Modal).

## ✅ Funcionalidades Implementadas

### 🌐 Área Pública (Landpage)
- **Interface Responsiva:** Layout adaptável (Mobile/Desktop) com **TailwindCSS**.
- **Navegação:** Menu fixo inteligente e rolagem suave entre seções.
- **Formulário:** Captura de Nome, Telefone, Email, Assunto e Mensagem.
- **Feedback:** Mensagens visuais de sucesso após o envio.

### 🔐 Painel Administrativo
- **Dashboard Visual:** Gráfico de linha interativo (**Chart.js**) exibindo o volume de mensagens dos últimos 7 dias.
- **Gestão de Mensagens:**
  - **Filtros:** Por Status (Nova/Respondida) e Período (Hoje).
  - **Busca:** Pesquisa em tempo real por nome ou conteúdo.
  - **CRUD via AJAX:** Visualizar, Editar e Excluir mensagens em **Modais** (sem refresh de página).
  - **Ações em Lote:** Selecionar múltiplas mensagens para excluir ou marcar como lidas.
- **Exportação:** Geração de relatórios em **CSV**.
- **Segurança:** Autenticação Django (Login/Logout) protegendo todas as rotas internas.

---

## 🧰 Stack Tecnológico Detalhado

| Camada          | Tecnologia                    | Versão | Uso                                  |
|-----------------|-------------------------------|--------|--------------------------------------|
| Backend         | Django                        | 5.0+   | Framework principal                  |
| Frontend        | HTML5, CSS3, JavaScript       | ES6    | Interface do usuário                 |
| Estilização     | TailwindCSS                   | 3.4+   | Framework CSS (via CDN)              |
| Componentes     | Flowbite                      | 2.2+   | Componentes de UI (Modais/Tabelas)   |
| Gráficos        | Chart.js                      | 4.4+   | Visualização de dados                |
| Ícones          | Font Awesome                  | 6.5+   | Biblioteca de ícones                 |
| Fontes          | Google Fonts (Inter)          | —      | Tipografia moderna                   |
| Banco de Dados  | SQLite                        | 3.x    | Desenvolvimento local                |

---

## 🚀 Como rodar o projeto

### Pré-requisitos
- Python 3.10+ instalado.

### 1. Clone o repositório

```bash
git clone https://github.com/Carlos-bub/projeto_estagio_2026_1.git
``` 

```bash
cd projeto_estagio_2026_1
```
### 2. Configure o Ambiente Virtual
Para Windows
```bash
python -m venv venv
```
```bash
venv\Scripts\activate
```
Para Linux/Mac
```bash
python3 -m venv venv
```
```bash
source venv/bin/activate
```
### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Prepare o Banco de Dados
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crie o Administrador
```bash
python manage.py createsuperuser
```
(Siga as instruções para definir email e senha)

### 6. Execute o Servidor
```bash
python manage.py runserver
```
### 📍 Rotas Principais
| Página            | URL               | Descrição                                 |
|------------------|-------------------|--------------------------------------------|
| Landpage         | `/`               | Página pública da aplicação                |
| Login            | `/login/`         | Acesso administrativo                     |
| Painel           | `/painel/`        | Lista de mensagens e gestão               |
| Dashboard        | `/dashboard/`     | Métricas e gráficos                       |
| Configurações    | `/configuracoes/` | Alteração de senha do administrador       |

---
(Para fazer login use o usuario criado no passo 5)
### 🔌 Endpoints da API (AJAX)

Estes endpoints retornam JSON e são utilizados pelo JavaScript para manipular dados sem recarregar a página.

| Rota | Método | Descrição | Parâmetros Necessários |
| :--- | :---: | :--- | :--- |
| `/api/mensagem/<id>/` | `GET` | Retorna dados de uma mensagem (JSON) | `id` (URL) |
| `/painel/editar/<id>/` | `POST` | Atualiza uma mensagem existente | `FormData` (via Body) |
| `/painel/deletar/<id>/` | `POST` | Exclui uma mensagem permanentemente | `csrfmiddlewaretoken` |
| `/painel/acao-lote/` | `POST` | Executa ações em massa (ex: marcar lidas) | `acao`, `ids[]` |
### 🧠 Decisões Técnicas

1.  **TailwindCSS via CDN:**
    Optei por utilizar o Tailwind via CDN para agilizar o desenvolvimento e focar na lógica do Django e nas regras de negócio, eliminando a complexidade de configurar pipelines de build (Node.js) para este escopo de teste.

2.  **JavaScript nos Templates:**
    Mantive os scripts dentro dos arquivos HTML (`painel.html`, `dashboard.html`) intencionalmente. Isso facilitou a injeção direta de variáveis do contexto do Django (como o `csrf_token` para segurança e os dados JSON para os gráficos) sem a necessidade de criar endpoints de API adicionais apenas para configuração.

3.  **Fetch API vs Recarregamento:**
    Para as ações de visualizar, editar e excluir, utilizei requisições assíncronas (Fetch API). Isso proporciona uma experiência de usuário (UX) muito superior, similar a uma SPA, evitando que o administrador perca o contexto ou a posição da rolagem a cada ação realizada.
    

    ---

## 📁 Estrutura do Projeto

```text
tork-bell/
├── setup/                    # Configurações Django
├── website/                  # Aplicação principal
│   ├── migrations/          # Migrações do banco
│   ├── static/             # Arquivos estáticos
│   ├── templates/          # Templates HTML
│   ├── models.py           # Modelos de dados
│   ├── views.py            # Lógica de negócio
│   ├── forms.py            # Formulários
│   └── urls.py             # Rotas da app
├── db.sqlite3              # Banco de dados
├── manage.py               # CLI Django
└── requirements.txt        # Dependências
```
Desenvolvido por Carlos Henrique Lima do Nascimento
- [GitHub](https://github.com/Carlos-bub)
- [LinkedIn](https://www.linkedin.com/in/carlos-henrique-nascimento-dev/)
