CREATE TABLE IF NOT EXISTS t_pessoa (
    id_pessoa SERIAL PRIMARY KEY,
    nome_pessoa TEXT,
    idade_pessoa INT,
    cpf_pessoa TEXT UNIQUE,
    id_type_pessoa INT REFERENCES t_type_pessoa(id_type_pessoa)
);

CREATE TABLE IF NOT EXISTS t_type_pessoa (
    id_type_pessoa SERIAL PRIMARY KEY,
    type_pessoa TEXT UNIQUE
);