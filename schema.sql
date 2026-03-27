-- Tabela para perfis de usuários (baseada em UserProfile)
CREATE TABLE perfis_usuarios (
    uid VARCHAR(255) PRIMARY KEY,  -- Identificador único do usuário (mantido em inglês por ser sigla)
    nome_completo VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,  -- CPF normalizado (somente dígitos)
    telefone VARCHAR(20),
    data_nascimento DATE,
    aceitou_termos_em TIMESTAMP,
    aceitou_privacidade_em TIMESTAMP,
    endereco_cep VARCHAR(10),
    endereco_rua VARCHAR(255),
    endereco_numero VARCHAR(10),
    endereco_bairro VARCHAR(255),
    endereco_cidade VARCHAR(255),
    endereco_estado VARCHAR(2)
);

-- Tabela para contatos confiáveis (subcollection de perfis_usuarios)
CREATE TABLE contatos_confiaveis (
    id VARCHAR(255) PRIMARY KEY,
    uid VARCHAR(255) NOT NULL,  -- Chave estrangeira para perfis_usuarios.uid
    nome VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    relacao VARCHAR(100),  -- Ex.: "pai", "amigo", etc.
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE
);

-- Tabela para eventos de SOS (baseada em SosEvent)
CREATE TABLE eventos_sos (
    id VARCHAR(255) PRIMARY KEY,
    uid VARCHAR(255) NOT NULL,  -- Chave estrangeira para perfis_usuarios.uid
    tipo ENUM('padrao', 'silencioso') NOT NULL,  -- 'default' -> 'padrao', 'silent' -> 'silencioso'
    acionado_em TIMESTAMP NOT NULL,
    latitude DECIMAL(10, 8) NULL,
    longitude DECIMAL(11, 8) NULL,
    contatos JSON,  -- Array de strings (IDs de contatos), armazenado como JSON
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE
);

-- Tabela para conteúdo informativo (adminContent, com subcollections noticias/direitos)
CREATE TABLE conteudo_administrativo (
    id VARCHAR(255) PRIMARY KEY,
    secao VARCHAR(50) NOT NULL,  -- 'news' -> 'noticias', 'rights' -> 'direitos'
    titulo VARCHAR(255) NOT NULL,
    subtitulo VARCHAR(255),
    descricao TEXT,
    categoria VARCHAR(100),  -- ContentCategory (ex.: "apoio", "violencia")
    tipo VARCHAR(50),  -- ContentKind ('noticia', 'boletim', 'auto_defesa', 'manual', 'lei', etc.)
    url_externa VARCHAR(500),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabela para usuários do Firebase Auth (baseada em users.json, para referência)
CREATE TABLE usuarios_firebase (
    id_local VARCHAR(255) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    email_verificado BOOLEAN DEFAULT FALSE,
    hash_senha VARCHAR(255),  -- Hash do Firebase (não usar em produção real)
    sal VARCHAR(255),
    ultimo_login_em TIMESTAMP,
    criado_em TIMESTAMP
);