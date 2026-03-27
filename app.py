import streamlit as st
import sqlite3
import json
import datetime
import pandas as pd
import altair as alt
from dateutil.relativedelta import relativedelta

# Função para calcular idade
def calcular_idade(data_nasc_str):
    if not data_nasc_str:
        return None
    try:
        data_nasc = datetime.datetime.fromisoformat(data_nasc_str)
        hoje = datetime.datetime.now()
        idade = relativedelta(hoje, data_nasc).years
        return idade
    except:
        return None

# Configuração da conexão com o banco de dados SQLite
def get_connection():
    try:
        conn = sqlite3.connect('se_cuida_mulher.db')
        conn.row_factory = sqlite3.Row  # Para retornar resultados como dicionários
        return conn
    except sqlite3.Error as e:
        st.error(f"Erro ao conectar ao banco de dados: {e}")
        return None

# Função para executar query e retornar resultados
def execute_query(query, params=None):
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            if query.strip().upper().startswith('SELECT'):
                results = cursor.fetchall()
                return [dict(row) for row in results]  # Converter para lista de dicts
            else:
                conn.commit()
                return cursor.rowcount
        except sqlite3.Error as e:
            st.error(f"Erro ao executar query: {e}")
        finally:
            conn.close()
    return None

# Página Home
def home():
    st.title("Se Cuida Mulher - Dashboard")
    st.write("Bem-vindo ao sistema de segurança para mulheres.")

    # Métricas do Dashboard
    st.subheader("Estatísticas Gerais")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        perfis_count = execute_query("SELECT COUNT(*) as count FROM perfis_usuarios")
        st.metric("Total de Perfis", perfis_count[0]['count'] if perfis_count else 0)
    with col2:
        contatos_count = execute_query("SELECT COUNT(*) as count FROM contatos_confiaveis")
        st.metric("Contatos Confiáveis", contatos_count[0]['count'] if contatos_count else 0)
    with col3:
        eventos_count = execute_query("SELECT COUNT(*) as count FROM eventos_sos")
        st.metric("Eventos SOS", eventos_count[0]['count'] if eventos_count else 0)
    with col4:
        conteudos_count = execute_query("SELECT COUNT(*) as count FROM conteudo_administrativo")
        st.metric("Conteúdos", conteudos_count[0]['count'] if conteudos_count else 0)

    # Tabela de Resumo de Eventos SOS por Tipo
    st.subheader("Resumo de Eventos SOS por Tipo")
    eventos_resumo = execute_query("""
    SELECT tipo, COUNT(*) as quantidade
    FROM eventos_sos
    GROUP BY tipo
    """)
    if eventos_resumo:
        st.table(eventos_resumo)
    else:
        st.write("Nenhum evento registrado.")

    # Tabela de Distribuição de Perfis por Estado
    st.subheader("Distribuição de Perfis por Estado")
    perfis_estado = execute_query("""
    SELECT endereco_estado, COUNT(*) as quantidade
    FROM perfis_usuarios
    GROUP BY endereco_estado
    ORDER BY quantidade DESC
    """)
    if perfis_estado:
        st.table(perfis_estado)
        estado_df = pd.DataFrame(perfis_estado)
        if not estado_df.empty:
            st.subheader("Gráfico de Pizza: Perfis por Estado")
            pie = alt.Chart(estado_df).mark_arc(innerRadius=50).encode(
                theta=alt.Theta(field="quantidade", type="quantitative"),
                color=alt.Color(field="endereco_estado", type="nominal", legend=alt.Legend(title="Estado")),
                tooltip=["endereco_estado", "quantidade"]
            )
            st.altair_chart(pie, use_container_width=True)
    else:
        st.write("Nenhum perfil registrado.")

    # Gráfico de Barras: Eventos SOS por Tipo
    if eventos_resumo:
        st.subheader("Gráfico de Barras: Eventos SOS por Tipo")
        eventos_df = pd.DataFrame(eventos_resumo)
        st.bar_chart(eventos_df.set_index("tipo"))

# Página Perfis de Usuários
def perfis_usuarios():
    st.title("Perfis de Usuários")

    # Filtros
    st.subheader("Filtros")
    col1, col2 = st.columns(2)
    with col1:
        idade_min = st.slider("Idade Mínima", 0, 100, 0)
    with col2:
        idade_max = st.slider("Idade Máxima", 0, 100, 100)

    # Buscar perfis
    perfis = execute_query("SELECT * FROM perfis_usuarios")
    if perfis:
        # Filtrar por idade
        perfis_filtrados = []
        for perfil in perfis:
            idade = calcular_idade(perfil['data_nascimento'])
            if idade is not None and idade_min <= idade <= idade_max:
                perfil['idade'] = idade
                perfis_filtrados.append(perfil)
            elif idade is None and idade_min == 0 and idade_max == 100:  # Incluir se idade não calculada e filtros abertos
                perfil['idade'] = 'N/A'
                perfis_filtrados.append(perfil)

        st.subheader(f"Lista de Perfis ({len(perfis_filtrados)} encontrados)")
        if perfis_filtrados:
            # Mostrar apenas colunas relevantes
            df = st.dataframe(perfis_filtrados)
        else:
            st.write("Nenhum perfil encontrado com os filtros aplicados.")
    else:
        st.write("Nenhum perfil encontrado.")

# Página Contatos Confiáveis
def contatos_confiaveis():
    st.title("Contatos Confiáveis")
    st.subheader("Lista de Contatos")
    contatos = execute_query("SELECT * FROM contatos_confiaveis")
    if contatos:
        st.dataframe(contatos)
    else:
        st.write("Nenhum contato encontrado.")

# Página Eventos SOS
def eventos_sos():
    st.title("Eventos SOS")
    st.subheader("Lista de Eventos")
    eventos = execute_query("SELECT * FROM eventos_sos")
    if eventos:
        for evento in eventos:
            evento['contatos'] = json.loads(evento['contatos']) if evento['contatos'] else []
        st.dataframe(eventos)
    else:
        st.write("Nenhum evento encontrado.")

# Página Conteúdo Administrativo
def conteudo_administrativo():
    st.title("Conteúdo Administrativo")
    st.subheader("Lista de Conteúdos")
    conteudos = execute_query("SELECT * FROM conteudo_administrativo")
    if conteudos:
        st.dataframe(conteudos)
    else:
        st.write("Nenhum conteúdo encontrado.")

# Navegação
pages = {
    "Home": home,
    "Perfis de Usuários": perfis_usuarios,
    "Contatos Confiáveis": contatos_confiaveis,
    "Eventos SOS": eventos_sos,
    "Conteúdo Administrativo": conteudo_administrativo
}

st.sidebar.title("Navegação")
page = st.sidebar.radio("Ir para", list(pages.keys()))

pages[page]()