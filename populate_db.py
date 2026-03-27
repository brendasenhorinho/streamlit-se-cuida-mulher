import sqlite3
import json
import datetime

# Conectar ao banco
conn = sqlite3.connect('se_cuida_mulher.db')
cursor = conn.cursor()

# Dados fictícios para perfis_usuarios
perfis = [
    ('uid001', 'Maria Silva', 'maria.silva@email.com', '12345678901', '11987654321', '1990-05-15', '2023-01-01T10:00:00', '2023-01-01T10:00:00', '01234567', 'Rua das Flores', '123', 'Centro', 'São Paulo', 'SP'),
    ('uid002', 'Ana Costa', 'ana.costa@email.com', '23456789012', '11876543210', '1985-08-20', '2023-02-01T11:00:00', '2023-02-01T11:00:00', '09876543', 'Av. Brasil', '456', 'Jardim', 'Rio de Janeiro', 'RJ'),
    ('uid003', 'Carla Santos', 'carla.santos@email.com', '34567890123', '11765432109', '1992-12-10', '2023-03-01T12:00:00', '2023-03-01T12:00:00', '05678901', 'Rua Verde', '789', 'Bairro Novo', 'Belo Horizonte', 'MG'),
    ('uid004', 'Juliana Pereira', 'juliana.pereira@email.com', '45678901234', '11654321098', '1988-03-25', '2023-04-01T13:00:00', '2023-04-01T13:00:00', '03456789', 'Praça Central', '101', 'Centro Histórico', 'Salvador', 'BA'),
    ('uid005', 'Fernanda Lima', 'fernanda.lima@email.com', '56789012345', '11543210987', '1995-07-30', '2023-05-01T14:00:00', '2023-05-01T14:00:00', '07890123', 'Rua Azul', '202', 'Vila Nova', 'Curitiba', 'PR')
]

cursor.executemany("""
INSERT OR IGNORE INTO perfis_usuarios (uid, nome_completo, email, cpf, telefone, data_nascimento, aceitou_termos_em, aceitou_privacidade_em, endereco_cep, endereco_rua, endereco_numero, endereco_bairro, endereco_cidade, endereco_estado)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", perfis)

# Dados fictícios para contatos_confiaveis
contatos = [
    ('cont001', 'uid001', 'João Silva', '11987654322', 'pai'),
    ('cont002', 'uid001', 'Maria Oliveira', '11987654323', 'amiga'),
    ('cont003', 'uid002', 'Pedro Costa', '11876543211', 'irmão'),
    ('cont004', 'uid002', 'Sofia Costa', '11876543212', 'mãe'),
    ('cont005', 'uid003', 'Lucas Santos', '11765432110', 'namorado'),
    ('cont006', 'uid004', 'Roberto Pereira', '11654321099', 'tio'),
    ('cont007', 'uid005', 'Gabriela Lima', '11543210988', 'irmã')
]

cursor.executemany("""
INSERT OR IGNORE INTO contatos_confiaveis (id, uid, nome, telefone, relacao)
VALUES (?, ?, ?, ?, ?)
""", contatos)

# Dados fictícios para eventos_sos
eventos = [
    ('evt001', 'uid001', 'padrao', '2023-06-01T15:00:00', -23.550520, -46.633308, json.dumps(['cont001', 'cont002'])),
    ('evt002', 'uid002', 'silencioso', '2023-07-01T16:00:00', -22.906847, -43.172896, json.dumps(['cont003'])),
    ('evt003', 'uid003', 'padrao', '2023-08-01T17:00:00', -19.919068, -43.938575, json.dumps(['cont005'])),
    ('evt004', 'uid004', 'padrao', '2023-09-01T18:00:00', -12.971399, -38.501629, json.dumps(['cont006'])),
    ('evt005', 'uid005', 'silencioso', '2023-10-01T19:00:00', -25.428954, -49.267137, json.dumps(['cont007']))
]

cursor.executemany("""
INSERT OR IGNORE INTO eventos_sos (id, uid, tipo, acionado_em, latitude, longitude, contatos)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", eventos)

# Dados fictícios para conteudo_administrativo
conteudos = [
    ('cnt001', 'noticias', 'Campanha contra Violência Doméstica', 'Nova lei em vigor', 'A nova lei aumenta as penas para agressores e oferece mais proteção às vítimas.', 'violencia', 'noticia', 'https://exemplo.com/noticia1'),
    ('cnt002', 'direitos', 'Direitos das Mulheres no Trabalho', 'Igualdade salarial', 'Entenda seus direitos trabalhistas e como denunciar discriminação.', 'apoio', 'lei', 'https://exemplo.com/direitos1'),
    ('cnt003', 'noticias', 'Auto-Defesa para Mulheres', 'Curso gratuito', 'Oficina de auto-defesa oferecida pela prefeitura.', 'auto_defesa', 'boletim', 'https://exemplo.com/noticia2'),
    ('cnt004', 'direitos', 'Violência Sexual: O que Fazer', 'Guia prático', 'Passos imediatos após uma agressão sexual.', 'violencia', 'manual', 'https://exemplo.com/direitos2'),
    ('cnt005', 'noticias', 'Rede de Apoio a Vítimas', 'Novos centros', 'Centros de atendimento psicológico e jurídico inaugurados.', 'apoio', 'noticia', 'https://exemplo.com/noticia3')
]

cursor.executemany("""
INSERT OR IGNORE INTO conteudo_administrativo (id, secao, titulo, subtitulo, descricao, categoria, tipo, url_externa)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", conteudos)

# Dados fictícios para usuarios_firebase
firebase_users = [
    ('fb001', 'maria.silva@email.com', 1, 'hash123', 'salt123', '2023-06-01T15:00:00', '2023-01-01T10:00:00'),
    ('fb002', 'ana.costa@email.com', 1, 'hash456', 'salt456', '2023-07-01T16:00:00', '2023-02-01T11:00:00'),
    ('fb003', 'carla.santos@email.com', 0, 'hash789', 'salt789', None, '2023-03-01T12:00:00'),
    ('fb004', 'juliana.pereira@email.com', 1, 'hash101', 'salt101', '2023-09-01T18:00:00', '2023-04-01T13:00:00'),
    ('fb005', 'fernanda.lima@email.com', 1, 'hash202', 'salt202', '2023-10-01T19:00:00', '2023-05-01T14:00:00')
]

cursor.executemany("""
INSERT OR IGNORE INTO usuarios_firebase (id_local, email, email_verificado, hash_senha, sal, ultimo_login_em, criado_em)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", firebase_users)

# Commit e fechar
conn.commit()
conn.close()

print("Dados fictícios inseridos com sucesso!")