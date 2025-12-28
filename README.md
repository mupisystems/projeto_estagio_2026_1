# 💪 SYSTEM GYM - Plataforma de Academia & Gestão de Leads

![Status do Projeto](https://img.shields.io/badge/Status-Concluído-green) ![Python Version](https://img.shields.io/badge/Python-3.12-blue) ![Django Version](https://img.shields.io/badge/Django-6.0-green)

## 📖 Sobre o Projeto

O **System Gym** é uma solução web completa desenvolvida para academias de alta performance. O projeto consiste em três pilares integrados:
1.  **Landing Page Institucional:** Uma vitrine moderna, responsiva e agressiva (estilo "Dark Mode") para apresentar a academia, seus diferenciais e capturar novos alunos.
2.  **Painel Administrativo Personalizado (CRM):** Um dashboard exclusivo para a equipe de vendas gerenciar leads e responder mensagens de forma ágil.
3.  **Interface Administrativa Nativa (Django Admin):** Configuração avançada do painel nativo do Django para superusuários, permitindo controle total sobre o banco de dados, gestão de usuários e auditoria do sistema com filtros e buscas personalizadas.

---

## 🚀 Funcionalidades

### 🌐 Área Pública (Landing Page)
* **Design Responsivo:** Layout fluido desenvolvido com **Tailwind CSS**, adaptável para Mobile e Desktop.
* **Carrossel de Planos Interativo:** Exibição horizontal dos preços com navegação fluida, efeitos de destaque e comportamento de *scroll snap* para uma experiência mobile nativa.
* **Slider Visual:** Apresentação dinâmica e automatizada da estrutura da academia (Banner Principal).
* **Formulário de Contato Inteligente:** Envio de mensagens com validação e feedback visual instantâneo (mensagens de sucesso) sem recarregar a página (âncoras).
* **Simulação de E-mail (Console):** Para facilitar o desenvolvimento e testes, os e-mails enviados pelo formulário são exibidos diretamente no **terminal**, simulando o envio real sem necessidade de servidor SMTP.
* **Seções Informativas:** Sobre nós, Depoimentos, Especialistas e Localização/Horários.

### 🔒 Área Administrativa (Painel)
* **Autenticação Segura:** Sistema de Login/Logout para administradores.
* **Gestão de Leads:** Listagem de todas as mensagens recebidas via formulário.
* **Status de Atendimento:** Indicadores visuais de mensagens "Pendentes" ou "Concluídas".
* **Integração com E-mail:** Link inteligente que abre diretamente o **Gmail** com o destinatário e assunto preenchidos automaticamente para agilizar a resposta.
* **Django Admin:** Acesso total ao backend via interface nativa do Django para gerenciamento de emergência.

---

~~## 🛠 Tecnologias Utilizadas

* **Backend:** [Python](https://www.python.org/) e [Django](https://www.djangoproject.com/)
* **Frontend**: HTML5, CSS3, Tailwind CSS e Alpine.js (Interatividade e Carrossel)
* **Banco de Dados:** SQLite (Padrão do Django)
* **Autenticação:** Django Auth System
* **Ferramentas:** Git, PyCharm~~


## 📦 Como Rodar a Aplicação

Siga o passo a passo abaixo para executar o projeto em sua máquina local.

### 1. Clone o repositório
```bash
git clone https://github.com/DoCarmo121/projeto_estagio_2026_1.git
cd projeto_estagio_2026_1
```

### 2. Crie e ative um ambiente virtual
Recomendado para isolar as dependências do projeto.
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o banco de dados
Crie as tabelas necessárias no banco de dados SQLite.
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Povoe o banco de dados (Opcional)
Carregue os dados iniciais de teste (mensagens) usando a fixture JSON.
```bash
python manage.py loaddata mensagens.json
```

### 6. Crie um superusuário
Para acessar o Painel Administrativo, você precisará de uma conta.
```bash
python manage.py createsuperuser
# Siga as instruções para definir usuário, e-mail e senha.
```

### 7. Execute o servidor
```bash
python manage.py runserver
```

### 8. Acesse a aplicação
Abra seu navegador e acesse os seguintes endereços:

* Landing Page (Pública): http://127.0.0.1:8000/
* Login do Admin: http://127.0.0.1:8000/login/
* Painel de Mensagens: http://127.0.0.1:8000/painel/ (Requer login)

---

## 📧 Contato

Desenvolvido por **João Gabriel do Carmo Brito**.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/joaogabrieldcb) 
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DoCarmo121)
