# carregar_sql.py
import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import urllib.parse

# Trata a senha
senha_codificada = urllib.parse.quote_plus("mdf@123!")

# Monta a URL usando a senha tratada
DATABASE_URL = f"postgresql://postgres:{senha_codificada}@localhost:5433/postgres"
engine = create_engine(DATABASE_URL)

print("⏳ Lendo e limpando dados do CSV...")
df = pd.read_csv("ai_student_impact_dataset.csv")

df = df.drop_duplicates()
df = df.fillna(df.median(numeric_only=True))

# Dicionários de tradução
traducao_cursos = {
    "Humanities": "Humanas", "Medical": "Medicina", "Engineering": "Engenharia",
    "Business": "Administração", "Computer Science": "Ciência da Computação", "Natural Sciences": "Ciências Naturais"
}
traducao_uso = {
    "Summarizing_Reading": "Resumo de Leituras", "Ideation": "Geração de Ideias",
    "Copywriting/Drafting": "Produção de Textos", "Debugging/Troubleshooting": "Correção de Código",
    "Direct_Answer_Generation": "Geração de Respostas"
}
traducao_politica = {
    "Strict_Ban": "Proibição Total", "Allowed_With_Citation": "Permitido com Citação", "Actively_Encouraged": "Incentivado"
}
traducao_burnout = {
    "Low": "Baixo", "Medium": "Médio", "High": "Alto"
}

df["Major_Category"] = df["Major_Category"].replace(traducao_cursos)
df["Primary_Use_Case"] = df["Primary_Use_Case"].replace(traducao_uso)
df["Institutional_Policy"] = df["Institutional_Policy"].replace(traducao_politica)
df["Burnout_Risk_Level"] = df["Burnout_Risk_Level"].replace(traducao_burnout)

print("⚡ Populando tabelas de dimensões...")
cursos_unicos = pd.DataFrame({"nome_curso": df["Major_Category"].unique()})
cursos_unicos.to_sql("curso", engine, if_exists="append", index=False)

usos_unicos = pd.DataFrame({"descricao_uso": df["Primary_Use_Case"].unique()})
usos_unicos.to_sql("caso_uso", engine, if_exists="append", index=False)

politicas_unicas = pd.DataFrame({"descricao_politica": df["Institutional_Policy"].unique()})
politicas_unicas.to_sql("politica_institucional", engine, if_exists="append", index=False)

# Nova dimensão de estudantes
estudantes_unicos = df[["Student_ID", "Year_of_Study"]].drop_duplicates()
estudantes_unicos.columns = ["student_id_original", "ano_estudo"]
estudantes_unicos.to_sql("estudante", engine, if_exists="append", index=False)

print("🔗 Mapeando chaves estrangeiras...")
db_curso = pd.read_sql("SELECT id_curso, nome_curso FROM curso", engine)
db_uso = pd.read_sql("SELECT id_uso, descricao_uso FROM caso_uso", engine)
db_politica = pd.read_sql("SELECT id_politica, descricao_politica FROM politica_institucional", engine)
db_estudante = pd.read_sql("SELECT id_estudante, student_id_original FROM estudante", engine)

df = df.merge(db_curso, left_on="Major_Category", right_on="nome_curso")
df = df.merge(db_uso, left_on="Primary_Use_Case", right_on="descricao_uso")
df = df.merge(db_politica, left_on="Institutional_Policy", right_on="descricao_politica")
df = df.merge(db_estudante, left_on="Student_ID", right_on="student_id_original")

# Filtrando colunas para a tabela de métricas principal
df_principal = df[[
    "id_estudante", "id_curso", "id_uso", "id_politica",
    "Weekly_GenAI_Hours", "Traditional_Study_Hours",
    "Pre_Semester_GPA", "Post_Semester_GPA",
    "Perceived_AI_Dependency", "Anxiety_Level_During_Exams",
    "Burnout_Risk_Level"
]].copy()

df_principal.columns = [
    "id_estudante", "id_curso", "id_uso", "id_politica",
    "weekly_genai_hours", "traditional_study_hours",
    "pre_semester_gpa", "post_semester_gpa",
    "perceived_ai_dependency", "anxiety_level_during_exams",
    "burnout_risk_level"
]

print("🚀 Populando tabela principal impacto_ia...")
df_principal.to_sql("impacto_ia", engine, if_exists="append", index=False)

print("✅ Ingestão no PostgreSQL finalizada com sucesso!")