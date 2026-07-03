# 📊 Impacto da IA na Educação: SQL vs NoSQL

<p align="center">
  <img src="https://www.vectorlogo.zone/logos/postgresql/postgresql-icon.svg" alt="PostgreSQL" width="70" height="70"/>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="https://www.vectorlogo.zone/logos/elastic/elastic-icon.svg" alt="Elasticsearch" width="70" height="70"/>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="https://www.vectorlogo.zone/logos/elasticco_kibana/elasticco_kibana-icon.svg" alt="Kibana" width="70" height="70"/>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="https://streamlit.io/images/brand/streamlit-mark-color.svg" alt="Streamlit" width="70" height="70"/>
</p>

Este projeto foi desenvolvido como parte da adaptação do Trabalho Final de Banco de Dados. O objetivo principal é comparar o consumo e a renderização de dados utilizando duas abordagens distintas de armazenamento para a mesma interface frontend (Streamlit):

1. **Ambiente Relacional (SQL):** Consumindo dados de uma base relacional normalizada via PostgreSQL (`app_sql.py`).
2. **Ambiente Não Relacional (NoSQL):** Consumindo documentos estruturados nativamente via Elasticsearch (`app_elastic.py`).

---

# 🛠️ Pré-requisitos

Antes de iniciar, certifique-se de que você possui instalado:

- Python **3.10** ou superior
- **PostgreSQL** em execução na porta **5432**
- **Elasticsearch** em execução na porta **9200**
- **Kibana** (opcional)

---

# 🚀 Passo a Passo de Configuração

## 1. Criar o Ambiente Virtual

Abra um terminal na pasta raiz do projeto e execute:

```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente virtual (Windows)
.venv\Scripts\activate
```

---

## 2. Instalar as Dependências

Crie um arquivo chamado **requirements.txt** na raiz do projeto com o seguinte conteúdo:

```txt
pandas
numpy
streamlit
matplotlib
elasticsearch
SQLAlchemy
psycopg2-binary
```

Depois instale todas as dependências:

```bash
pip install -r requirements.txt
```

---

# 📦 Ingestão de Dados (Carga Inicial)

Antes de executar os dashboards, é necessário importar o arquivo **ai_student_impact_dataset.csv** para os bancos de dados.

## PostgreSQL

```bash
python carregar_sql.py
```

## Elasticsearch

```bash
python carregar_elastic.py
```

---

# 🖥️ Executando os Dashboards

Os dois dashboards podem ser executados simultaneamente.

## Opção A — Script de Automação (Recomendado)

Caso exista o arquivo **rodar_dashboard.bat**, execute:

```bash
rodar_dashboard.bat
```

---

## Opção B — Execução Manual

### PowerShell

```powershell
Start-Process streamlit -ArgumentList "run app_sql.py --server.port 8501"; Start-Process streamlit -ArgumentList "run app_elastic.py --server.port 8502"
```

### Prompt de Comando (CMD)

```cmd
start /b streamlit run app_sql.py --server.port 8501 & start /b streamlit run app_elastic.py --server.port 8502
```

---

# 🔗 Acesso aos Dashboards

Após a inicialização dos servidores, acesse:

- **Dashboard SQL:** http://localhost:8501
- **Dashboard Elasticsearch:** http://localhost:8502

---

# 📚 Tecnologias Utilizadas

- PostgreSQL
- Elasticsearch
- Kibana
- Streamlit
- Pandas
- NumPy
- SQLAlchemy
- Matplotlib

---

## 👨‍💻 Projeto Acadêmico

Projeto desenvolvido para a disciplina **Banco de Dados para Cientistas de Dados**, com o objetivo de comparar o desempenho e a flexibilidade entre bancos de dados **SQL** e **NoSQL** utilizando uma mesma aplicação frontend construída em **Streamlit**.