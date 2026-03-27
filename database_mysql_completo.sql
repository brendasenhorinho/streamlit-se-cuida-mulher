-- ============================================================================
-- DATABASE COMPLETO PARA MYSQL - PROJETO SE CUIDA MULHER
-- ============================================================================
-- Este arquivo contém:
-- ✓ Criação do banco de dados
-- ✓ Todas as 5 tabelas
-- ✓ Chaves estrangeiras e constraints
-- ✓ Dados fictícios completos
-- ============================================================================

-- Criar banco de dados
CREATE DATABASE IF NOT EXISTS se_cuida_mulher;
USE se_cuida_mulher;

-- ============================================================================
-- TABELA 1: perfis_usuarios
-- ============================================================================
CREATE TABLE perfis_usuarios (
    uid VARCHAR(255) PRIMARY KEY,
    nome_completo VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    telefone VARCHAR(20),
    data_nascimento DATE,
    aceitou_termos_em TIMESTAMP NULL,
    aceitou_privacidade_em TIMESTAMP NULL,
    endereco_cep VARCHAR(10),
    endereco_rua VARCHAR(255),
    endereco_numero VARCHAR(10),
    endereco_bairro VARCHAR(255),
    endereco_cidade VARCHAR(255),
    endereco_estado VARCHAR(2),
    INDEX idx_email (email),
    INDEX idx_cpf (cpf)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABELA 2: contatos_confiaveis
-- ============================================================================
CREATE TABLE contatos_confiaveis (
    id VARCHAR(255) PRIMARY KEY,
    uid VARCHAR(255) NOT NULL,
    nome VARCHAR(255) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    relacao VARCHAR(100),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE,
    INDEX idx_uid (uid),
    INDEX idx_relacao (relacao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABELA 3: eventos_sos
-- ============================================================================
CREATE TABLE eventos_sos (
    id VARCHAR(255) PRIMARY KEY,
    uid VARCHAR(255) NOT NULL,
    tipo ENUM('padrao', 'silencioso') NOT NULL,
    acionado_em TIMESTAMP NOT NULL,
    latitude DECIMAL(10, 8) NULL,
    longitude DECIMAL(11, 8) NULL,
    contatos JSON,
    FOREIGN KEY (uid) REFERENCES perfis_usuarios(uid) ON DELETE CASCADE,
    INDEX idx_uid (uid),
    INDEX idx_acionado_em (acionado_em),
    INDEX idx_tipo (tipo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABELA 4: conteudo_administrativo
-- ============================================================================
CREATE TABLE conteudo_administrativo (
    id VARCHAR(255) PRIMARY KEY,
    secao VARCHAR(50) NOT NULL,
    titulo VARCHAR(255) NOT NULL,
    subtitulo VARCHAR(255),
    descricao TEXT,
    categoria VARCHAR(100),
    tipo VARCHAR(50),
    url_externa VARCHAR(500),
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_secao (secao),
    INDEX idx_categoria (categoria),
    INDEX idx_tipo (tipo),
    INDEX idx_criado_em (criado_em)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- TABELA 5: usuarios_firebase
-- ============================================================================
CREATE TABLE usuarios_firebase (
    id_local VARCHAR(255) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    email_verificado BOOLEAN DEFAULT FALSE,
    hash_senha VARCHAR(255),
    sal VARCHAR(255),
    ultimo_login_em TIMESTAMP NULL,
    criado_em TIMESTAMP NULL,
    INDEX idx_email (email),
    INDEX idx_criado_em (criado_em)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- INSERÇÃO DE DADOS FICTÍCIOS
-- ============================================================================

-- ============================================================================
-- DADOS: perfis_usuarios (5 usuárias)
-- ============================================================================
INSERT INTO perfis_usuarios (
    uid, nome_completo, email, cpf, telefone, data_nascimento,
    aceitou_termos_em, aceitou_privacidade_em,
    endereco_cep, endereco_rua, endereco_numero, endereco_bairro,
    endereco_cidade, endereco_estado
) VALUES
('uid001', 'Maria Silva', 'maria.silva@email.com', '12345678901', '11987654321', '1990-05-15',
 '2023-01-01 10:00:00', '2023-01-01 10:00:00',
 '01234567', 'Rua das Flores', '123', 'Centro', 'São Paulo', 'SP'),

('uid002', 'Ana Costa', 'ana.costa@email.com', '23456789012', '11876543210', '1985-08-20',
 '2023-02-01 11:00:00', '2023-02-01 11:00:00',
 '09876543', 'Av. Brasil', '456', 'Jardim', 'Rio de Janeiro', 'RJ'),

('uid003', 'Carla Santos', 'carla.santos@email.com', '34567890123', '11765432109', '1992-12-10',
 '2023-03-01 12:00:00', '2023-03-01 12:00:00',
 '05678901', 'Rua Verde', '789', 'Bairro Novo', 'Belo Horizonte', 'MG'),

('uid004', 'Juliana Pereira', 'juliana.pereira@email.com', '45678901234', '11654321098', '1988-03-25',
 '2023-04-01 13:00:00', '2023-04-01 13:00:00',
 '03456789', 'Praça Central', '101', 'Centro Histórico', 'Salvador', 'BA'),

('uid005', 'Fernanda Lima', 'fernanda.lima@email.com', '56789012345', '11543210987', '1995-07-30',
 '2023-05-01 14:00:00', '2023-05-01 14:00:00',
 '07890123', 'Rua Azul', '202', 'Vila Nova', 'Curitiba', 'PR');

-- ============================================================================
-- DADOS: contatos_confiaveis (7 contatos)
-- ============================================================================
INSERT INTO contatos_confiaveis (id, uid, nome, telefone, relacao) VALUES
('cont001', 'uid001', 'João Silva', '11987654322', 'pai'),
('cont002', 'uid001', 'Maria Oliveira', '11987654323', 'amiga'),
('cont003', 'uid002', 'Pedro Costa', '11876543211', 'irmão'),
('cont004', 'uid002', 'Sofia Costa', '11876543212', 'mãe'),
('cont005', 'uid003', 'Lucas Santos', '11765432110', 'namorado'),
('cont006', 'uid004', 'Roberto Pereira', '11654321099', 'tio'),
('cont007', 'uid005', 'Gabriela Lima', '11543210988', 'irmã');

-- ============================================================================
-- DADOS: eventos_sos (5 eventos)
-- ============================================================================
INSERT INTO eventos_sos (id, uid, tipo, acionado_em, latitude, longitude, contatos) VALUES
('evt001', 'uid001', 'padrao', '2023-06-01 15:00:00', -23.550520, -46.633308, '["cont001", "cont002"]'),
('evt002', 'uid002', 'silencioso', '2023-07-01 16:00:00', -22.906847, -43.172896, '["cont003"]'),
('evt003', 'uid003', 'padrao', '2023-08-01 17:00:00', -19.919068, -43.938575, '["cont005"]'),
('evt004', 'uid004', 'padrao', '2023-09-01 18:00:00', -12.971399, -38.501629, '["cont006"]'),
('evt005', 'uid005', 'silencioso', '2023-10-01 19:00:00', -25.428954, -49.267137, '["cont007"]');

-- ============================================================================
-- DADOS: conteudo_administrativo (5 conteúdos)
-- ============================================================================
INSERT INTO conteudo_administrativo (id, secao, titulo, subtitulo, descricao, categoria, tipo, url_externa) VALUES
('cnt001', 'noticias', 'Campanha contra Violência Doméstica', 'Nova lei em vigor',
 'A nova lei aumenta as penas para agressores e oferece mais proteção às vítimas.',
 'violencia', 'noticia', 'https://exemplo.com/noticia1'),

('cnt002', 'direitos', 'Direitos das Mulheres no Trabalho', 'Igualdade salarial',
 'Entenda seus direitos trabalhistas e como denunciar discriminação.',
 'apoio', 'lei', 'https://exemplo.com/direitos1'),

('cnt003', 'noticias', 'Auto-Defesa para Mulheres', 'Curso gratuito',
 'Oficina de auto-defesa oferecida pela prefeitura.',
 'auto_defesa', 'boletim', 'https://exemplo.com/noticia2'),

('cnt004', 'direitos', 'Violência Sexual: O que Fazer', 'Guia prático',
 'Passos imediatos após uma agressão sexual.',
 'violencia', 'manual', 'https://exemplo.com/direitos2'),

('cnt005', 'noticias', 'Rede de Apoio a Vítimas', 'Novos centros',
 'Centros de atendimento psicológico e jurídico inaugurados.',
 'apoio', 'noticia', 'https://exemplo.com/noticia3');

-- ============================================================================
-- DADOS: usuarios_firebase (5 usuários Firebase)
-- ============================================================================
INSERT INTO usuarios_firebase (id_local, email, email_verificado, hash_senha, sal, ultimo_login_em, criado_em) VALUES
('fb001', 'maria.silva@email.com', TRUE, 'hash123', 'salt123', '2023-06-01 15:00:00', '2023-01-01 10:00:00'),
('fb002', 'ana.costa@email.com', TRUE, 'hash456', 'salt456', '2023-07-01 16:00:00', '2023-02-01 11:00:00'),
('fb003', 'carla.santos@email.com', FALSE, 'hash789', 'salt789', NULL, '2023-03-01 12:00:00'),
('fb004', 'juliana.pereira@email.com', TRUE, 'hash101', 'salt101', '2023-09-01 18:00:00', '2023-04-01 13:00:00'),
('fb005', 'fernanda.lima@email.com', TRUE, 'hash202', 'salt202', '2023-10-01 19:00:00', '2023-05-01 14:00:00');

-- ============================================================================
-- VERIFICAÇÃO FINAL
-- ============================================================================
SELECT 'Banco de dados criado com sucesso!' as status;
SELECT CONCAT(COUNT(*), ' perfis de usuários') FROM perfis_usuarios;
SELECT CONCAT(COUNT(*), ' contatos confiáveis') FROM contatos_confiaveis;
SELECT CONCAT(COUNT(*), ' eventos SOS') FROM eventos_sos;
SELECT CONCAT(COUNT(*), ' conteúdos administrativos') FROM conteudo_administrativo;
SELECT CONCAT(COUNT(*), ' usuários Firebase') FROM usuarios_firebase;
