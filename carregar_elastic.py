import pandas as pd
import numpy as np
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# Conexão 
es = Elasticsearch("http://localhost:9200")

# Nome do índice
INDEX_NAME = "impacto_estudantes"

# Definição do Mapping
mapping = {
    "mappings": {
        "properties": {
            "Student_ID": {"type": "integer"},
            "Major_Category": {"type": "keyword"},  # keyword para permitir agregações/filtros
            "Year_of_Study": {"type": "keyword"},
            "Primary_Use_Case": {"type": "keyword"},
            "Institutional_Policy": {"type": "keyword"},
            "Burnout_Risk_Level": {"type": "keyword"},
            "Weekly_GenAI_Hours": {"type": "float"},
            "Traditional_Study_Hours": {"type": "float"},
            "Pre_Semester_GPA": {"type": "float"},
            "Post_Semester_GPA": {"type": "float"},
            "Perceived_AI_Dependency": {"type": "integer"},
            "Anxiety_Level_During_Exams": {"type": "integer"}
        }
    }
}

# Criação do índice (elimina o antigo se já existir para evitar duplicações)
if es.indices.exists(index=INDEX_NAME):
    print("🗑️ A eliminar índice antigo '{INDEX_NAME}'...")
    es.indices.delete(index=INDEX_NAME)

print(f"✨ A criar novo índice '{INDEX_NAME}' com mapeamento estruturado...")
es.indices.create(index=INDEX_NAME, body=mapping)

# Leitura e Limpeza
print("⏳ A processar o CSV de origem...")
df = pd.read_csv("ai_student_impact_dataset.csv")
df = df.drop_duplicates()
df = df.fillna(df.median(numeric_only=True))

# traduções
traducao_cursos = {
    "Humanities": "Humanas", 
    "Medical": "Medicina", 
    "Engineering": "Engenharia",
    "Business": "Administração", 
    "Computer Science": "Ciência da Computação", 
    "Natural Sciences": "Ciências Naturais"
}
traducao_uso = {
    "Summarizing_Reading": "Resumo de Leituras", 
    "Ideation": "Geração de Ideias",
    "Copywriting/Drafting": "Produção de Textos", 
    "Debugging/Troubleshooting": "Correção de Código",
    "Direct_Answer_Generation": "Geração de Respostas"
}
traducao_politica = {
    "Strict_Ban": "Proibição Total", 
    "Allowed_With_Citation": "Permitido com Citação", 
    "Actively_Encouraged": "Incentivado"
}
traducao_burnout = {
    "Low": "Baixo", 
    "Medium": "Médio", 
    "High": "Alto"
}

df["Major_Category"] = df["Major_Category"].replace(traducao_cursos)
df["Primary_Use_Case"] = df["Primary_Use_Case"].replace(traducao_uso)
df["Institutional_Policy"] = df["Institutional_Policy"].replace(traducao_politica)
df["Burnout_Risk_Level"] = df["Burnout_Risk_Level"].replace(traducao_burnout)

# Preparação dos documentos JSON para o Bulk Insert
print("📦 A preparar registos para o ecossistema NoSQL...")
def gerar_documentos(dataframe):
    for _, row in dataframe.iterrows():
        yield {
            "_index": INDEX_NAME,
            "_source": {
                "Student_ID": int(row["Student_ID"]),
                "Major_Category": row["Major_Category"],
                "Year_of_Study": row["Year_of_Study"],
                "Weekly_GenAI_Hours": float(row["Weekly_GenAI_Hours"]),
                "Primary_Use_Case": row["Primary_Use_Case"],
                "Traditional_Study_Hours": float(row["Traditional_Study_Hours"]),
                "Perceived_AI_Dependency": int(row["Perceived_AI_Dependency"]),
                "Institutional_Policy": row["Institutional_Policy"],
                "Anxiety_Level_During_Exams": int(row["Anxiety_Level_During_Exams"]),
                "Post_Semester_GPA": float(row["Post_Semester_GPA"]),
                "Pre_Semester_GPA": float(row["Pre_Semester_GPA"]),
                "Burnout_Risk_Level": row["Burnout_Risk_Level"]
            }
        }

# Execução da carga em massa de alta performance
print("🚀 A iniciar o carregamento em massa (Bulk) no Elasticsearch...")
sucesso, erros = bulk(es, gerar_documentos(df))

print(f"✅ Ingestão NoSQL concluída! {sucesso} documentos inseridos com sucesso.")