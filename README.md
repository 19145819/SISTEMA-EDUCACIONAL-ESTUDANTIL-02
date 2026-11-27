# Sistema de Gestão Acadêmica e Catálogo de Produtos (Django)

![Python](https://img.shields.io/badge/Python-3.15%2B-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?style=flat&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=flat&logo=sqlite&logoColor=white)

Aplicação web desenvolvida em Python e Django para a **2ª Experiência de Aprendizagem (2ª EA — Modelos, templates, formulários e views no Django)**, dando continuidade ao projeto iniciado na 1ª EA. O sistema permite cadastrar e listar produtos diretamente pela interface web via `ModelForm`, sem depender do Django Admin, mantendo integrado o módulo acadêmico de alunos e cursos.

---

## Atendimento aos Requisitos da 2ª EA 
| Etapa | Requisito Solicitado | Implementação no Projeto |
| :--- | :--- | :--- |
| **Passo 1** | Modelo `Produto` em `models.py` com `nome`, `descrição`, `preço` e `validade` | Implementado em `produtos/models.py` utilizando `CharField`, `TextField`, `DecimalField` e `DateField`. |
| **Passo 2** | Template geral `base.html` contendo o bloco `content` | Criado em `produtos/templates/base.html` com barra de navegação unificada e `{% block content %}{% endblock %}`. |
| **Passo 3** | Formulário `ProdutoForm` em `forms.py` vinculado ao modelo | Implementado em `produtos/forms.py` herdando de `forms.ModelForm` com widgets HTML5 configurados. |
| **Passo 4** | View `produto_new(request)` salvando os dados no banco | Implementada em `produtos/views.py`, processando requisições `GET` e `POST`, validando o formulário e persistindo no SQLite via `form.save()`. |

---

## Estrutura do Projeto

```text
sistema-instituicao-estudantil/
├── core/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py              # Registro dos apps 'academico' e 'produtos', idioma pt-br
│   ├── urls.py                  # Roteamento global (/admin/, /, /alunos/, /cursos/, /produtos/)
│   └── wsgi.py
├── academico/                   # Módulo da 1ª EA (Alunos, Cursos e Django Admin)
│   ├── migrations/
│   ├── templates/academico/
│   ├── admin.py
│   ├── models.py                # Modelos Curso e Aluno (ManyToManyField)
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── produtos/                    # Módulo da 2ª EA (Cadastro via Django Forms e Templates)
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html            # Template base reutilizável com {% block content %}
│   │   └── produtos/
│   │       ├── produto_form.html  # Formulário web de cadastro de produtos
│   │       └── produto_list.html  # Listagem tabular de produtos cadastrados
│   ├── __init__.py
│   ├── admin.py                 # Registro de ProdutoAdmin no Django Admin
│   ├── apps.py
│   ├── forms.py                 # Formulário ProdutoForm (ModelForm)
│   ├── models.py                # Modelo Produto (nome, descricao, preco, validade)
│   ├── tests.py                 # Testes automatizados de renderização e persistência
│   ├── urls.py                  # Rotas /produtos/ e /produtos/novo/
│   └── views.py                 # Views produto_list e produto_new
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

---

## Rotas e Funcionalidades Disponíveis

### Módulo de Produtos (2ª EA)
- **`/produtos/novo/` (`produto_new`):** Exibe o formulário `ProdutoForm` (herdado de `base.html`) para cadastrar novos produtos diretamente no banco de dados sem utilizar o Django Admin.
- **`/produtos/` (`produto_list`):** Lista todos os produtos salvos com nome, descrição, preço formatado em reais e data de validade.

### Módulo Acadêmico (1ª EA)
- **`/` (`home`):** Página inicial com indicadores quantitativos de alunos e cursos.
- **`/alunos/` (`lista_alunos`):** Listagem de alunos cadastrados e seus respectivos cursos matriculados.
- **`/cursos/` (`lista_cursos`):** Listagem de cursos disponíveis e alunos inscritos.
- **`/admin/`:** Painel administrativo do Django para gestão completa de todos os modelos.

---

## Como Executar Localmente

### 1. Clonar o repositório
```bash
git clone https://github.com/SEU-USUARIO/sistema-instituicao-estudantil.git
cd sistema-instituicao-estudantil
```

### 2. Criar e ativar o ambiente virtual
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
python -m pip install -r requirements.txt
```

### 4. Aplicar as migrações e executar os testes automatizados
```bash
python manage.py migrate
python manage.py test
```

### 5. Iniciar o servidor de desenvolvimento
```bash
python manage.py runserver
```

Acesse no navegador:
- **Cadastrar Novo Produto (2ª EA):** `[http://127.0.0.1:8000/produtos/novo/](http://127.0.0.1:8000/produtos/novo/)`
- **Listar Produtos (2ª EA):** `[http://127.0.0.1:8000/produtos/](http://127.0.0.1:8000/produtos/)`
- **Módulo Acadêmico (1ª EA):** `[http://127.0.0.1:8000/](http://127.0.0.1:8000/)`
- **Django Admin:** `[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)`

---

## Autor

**Lucas Santos de Melo**  
Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) — 2ª Experiência de Aprendizagem (Modelos, Templates, Formulários e Views no Django)
