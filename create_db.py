import sqlite3

# Conectar ao banco SQLite (será criado se não existir)
conn = sqlite3.connect('se_cuida_mulher.db')
cursor = conn.cursor()

# Ler o schema do arquivo
with open('schema_sqlite.sql', 'r', encoding='utf-8') as f:
    schema = f.read()

# Executar o schema
cursor.executescript(schema)

# Confirmar e fechar
conn.commit()
conn.close()

print("Banco de dados SQLite criado com sucesso!")