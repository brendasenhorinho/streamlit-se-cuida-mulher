# Projeto Se Cuida Mulher - Streamlit App

Este é um aplicativo Streamlit para o projeto "Se Cuida Mulher", um sistema de segurança para mulheres. O app interage com um banco de dados SQLite local contendo informações sobre perfis de usuários, contatos confiáveis, eventos SOS e conteúdo administrativo.

## Pré-requisitos

- Python 3.11+
- Ambiente virtual configurado

## Instalação

1. Clone ou baixe o projeto.
2. Configure o ambiente virtual:
   ```
   python -m venv .venv
   .venv\Scripts\activate  # No Windows
   ```
3. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

## Configuração do Banco de Dados

1. Execute o script para criar o banco SQLite:
   ```
   python create_db.py
   ```
   Isso criará o arquivo `se_cuida_mulher.db` com as tabelas baseadas no `schema_sqlite.sql`.

2. (Opcional) Para adicionar dados fictícios para teste/apresentação:
   ```
   python populate_db.py
   ```
   Isso insere exemplos em todas as tabelas.

## Executando o App

Para executar o aplicativo Streamlit:

```
streamlit run app.py
```

O app será aberto no navegador em `http://localhost:8501`.

## Funcionalidades

- **Home**: Página inicial com descrição.
- **Perfis de Usuários**: Visualizar e adicionar perfis de usuários.
- **Contatos Confiáveis**: Gerenciar contatos de emergência.
- **Eventos SOS**: Visualizar e registrar eventos de SOS.
- **Conteúdo Administrativo**: Gerenciar conteúdo informativo (notícias, direitos).

## Notas

- O banco SQLite é local e não requer servidor MySQL.
- Dados são armazenados no arquivo `se_cuida_mulher.db`.
- Para produção, considere migrar para um banco mais robusto.