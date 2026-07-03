-- Tabelas de Dimensão
CREATE TABLE curso (
    id_curso SERIAL PRIMARY KEY,
    nome_curso VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE caso_uso (
    id_uso SERIAL PRIMARY KEY,
    descricao_uso VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE politica_institucional (
    id_politica SERIAL PRIMARY KEY,
    descricao_politica VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE estudante (
    id_estudante SERIAL PRIMARY KEY,
    student_id_original INTEGER UNIQUE NOT NULL,
    ano_estudo VARCHAR(50) NOT NULL
);

-- Tabela Principal (Métricas)
CREATE TABLE impacto_ia (
    id_impacto SERIAL PRIMARY KEY,
    id_estudante INTEGER NOT NULL REFERENCES estudante(id_estudante),
    id_curso INTEGER NOT NULL REFERENCES curso(id_curso),
    id_uso INTEGER NOT NULL REFERENCES caso_uso(id_uso),
    id_politica INTEGER NOT NULL REFERENCES politica_institucional(id_politica),
    weekly_genai_hours NUMERIC(5,2),
    traditional_study_hours NUMERIC(5,2),
    pre_semester_gpa NUMERIC(4,2),
    post_semester_gpa NUMERIC(4,2),
    perceived_ai_dependency INTEGER,
    anxiety_level_during_exams INTEGER,
    burnout_risk_level VARCHAR(50) NOT NULL
);

-- Índices nas Chaves Estrangeiras para otimização de consultas
CREATE INDEX idx_impacto_estudante ON impacto_ia(id_estudante);
CREATE INDEX idx_impacto_curso ON impacto_ia(id_curso);
CREATE INDEX idx_impacto_uso ON impacto_ia(id_uso);
CREATE INDEX idx_impacto_politica ON impacto_ia(id_politica);