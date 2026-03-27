-- Tabela para perfis de usuários (baseada em UserProfile)
CREATE TABLE IF NOT EXISTS perfis_usuarios (
    uid TEXT PRIMARY KEY,  -- Identificador único do usuário
    nome_completo TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    cpf TEXT UNIQUE NOT NULL,  -- CPF normalizado (somente dígitos)
    telefone TEXT,
    data_nascimento TEXT,  -- Usar formato YYYY-MM-DD
    aceitou_termos_em TEXT,  -- TIMESTAMP como TEXT
    aceitou_privacidade_em TEXT,
    endereco_cep TEXT,
    endereco_rua TEXT,
    endereco_numero TEXT,
    endereco_bairro TEXT,
    endereco_cidade TEXT,
    endereco_estado TEXT
);

-- Tabela para contatos confiáveis (subcollection de perfis_usuarios)
CREATE TABLE IF NOT EXISTS contatos_confiaveis (
    id TEXT PRIMARY KEY,
    uid TEXT NOT NULL,  -- Chave estrangeira para perfis_usuarios.uid
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    relacao TEXT,  -- Ex.: "pai", "amigo", etc.
    criado_em TEXT DEFAULT CURRENT_TIMESTAMP,  -- Usar CURRENT_TIMESTAMP
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE
);

-- Tabela para eventos de SOS (baseada em SosEvent)
CREATE TABLE IF NOT EXISTS eventos_sos (
    id TEXT PRIMARY KEY,
    uid TEXT NOT NULL,  -- Chave estrangeira para perfis_usuarios.uid
    tipo TEXT NOT NULL CHECK (tipo IN ('padrao', 'silencioso')),  -- Substituto para ENUM
    acionado_em TEXT NOT NULL,
    latitude REAL,  -- DECIMAL como REAL
    longitude REAL,
    contatos TEXT,  -- JSON como TEXT
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE
);

-- Tabela para conteúdo informativo (adminContent, com subcollections noticias/direitos)
CREATE TABLE IF NOT EXISTS conteudo_administrativo (
    id TEXT PRIMARY KEY,
    secao TEXT NOT NULL,  -- 'noticias', 'direitos'
    titulo TEXT NOT NULL,
    subtitulo TEXT,
    descricao TEXT,
    categoria TEXT,  -- ContentCategory (ex.: "apoio", "violencia")
    tipo TEXT,  -- ContentKind ('noticia', 'boletim', 'auto_defesa', 'manual', 'lei', etc.)
    url_externa TEXT,
    criado_em TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Tabela para usuários do Firebase Auth (baseada em users.json, para referência)
CREATE TABLE IF NOT EXISTS usuarios_firebase (
    id_local TEXT PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    email_verificado INTEGER DEFAULT 0,  -- BOOLEAN como INTEGER
    hash_senha TEXT,  -- Hash do Firebase (não usar em produção real)
    sal TEXT,
    ultimo_login_em TEXT,
    criado_em TEXT
);