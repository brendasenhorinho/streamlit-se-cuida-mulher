from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Criar documento
doc = Document()

# Título
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.add_run("Análise de Dados do Data Warehouse com Streamlit")
title_run.font.size = Pt(18)
title_run.font.bold = True

# Subtítulo
subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_run = subtitle.add_run("Projeto: Se Cuida Mulher")
subtitle_run.font.size = Pt(14)
subtitle_run.font.italic = True

doc.add_paragraph()

# 1. Visão Geral
heading1 = doc.add_heading("1. Visão Geral", level=1)
doc.add_paragraph(
    "No projeto Se Cuida Mulher, implementamos uma solução de análise de dados usando "
    "Streamlit que conecta dados armazenados em um banco SQLite (equivalente a um Data Warehouse local) "
    "e os transforma em visualizações interativas e inteligíveis para apoio à tomada de decisão."
)

# 2. Carregamento e Processamento de Dados
heading2 = doc.add_heading("2. Carregamento e Processamento de Dados", level=1)

doc.add_heading("Fonte de Dados:", level=2)
p = doc.add_paragraph()
p.add_run("Banco SQLite (se_cuida_mulher.db) com 5 tabelas principais:\n").font.bold = True
doc.add_paragraph("perfis_usuarios - Dados demográficos de usuárias", style='List Bullet')
doc.add_paragraph("eventos_sos - Registros de acionamentos de SOS", style='List Bullet')
doc.add_paragraph("contatos_confiaveis - Redes de proteção", style='List Bullet')
doc.add_paragraph("conteudo_administrativo - Recursos informativos", style='List Bullet')
doc.add_paragraph("usuarios_firebase - Autenticação e acesso", style='List Bullet')

doc.add_heading("Processamento em Tempo Real:", level=2)
doc.add_paragraph(
    "O aplicativo executa queries SQL dinamicamente, garantindo que dados sempre refletem "
    "o estado atual do banco."
)

# 3. Visualizações Implementadas
heading3 = doc.add_heading("3. Visualizações Implementadas", level=1)

doc.add_heading("a) Dashboard com Métricas (KPIs)", level=2)
doc.add_paragraph("[Total de Perfis: 5] [Contatos: 7] [Eventos SOS: 5] [Conteúdos: 5]")
doc.add_paragraph("Exibe rapidamente o volume de dados chave", style='List Bullet')
doc.add_paragraph("Permite compreender o tamanho da população atendida", style='List Bullet')
doc.add_paragraph("Apoio à decisão: Identificar crescimento da base de usuárias", style='List Bullet')

doc.add_heading("b) Gráfico de Barras - Eventos SOS por Tipo", level=2)
doc.add_paragraph("Visualiza distribuição de SOS (padrão vs. silencioso)", style='List Bullet')
doc.add_paragraph("Facilita identificação de padrões de emergências", style='List Bullet')
doc.add_paragraph("Decisão: Adequar recursos de resposta conforme tipo predominante", style='List Bullet')

doc.add_heading("c) Gráfico de Pizza - Distribuição Geográfica", level=2)
doc.add_paragraph("Mostra concentração de usuárias por estado (SP, RJ, MG, BA, PR)", style='List Bullet')
doc.add_paragraph("Indicador de cobertura regional", style='List Bullet')
doc.add_paragraph("Decisão: Planejar expansão ou intensificar atuação em regiões", style='List Bullet')

doc.add_heading("d) Tabelas Detalhadas com Resumos", level=2)
doc.add_paragraph("Eventos SOS agrupados por tipo", style='List Bullet')
doc.add_paragraph("Perfis distribuídos geograficamente", style='List Bullet')
doc.add_paragraph("Permite drilldown em dados específicos", style='List Bullet')

# 4. Interatividade e Filtragem
heading4 = doc.add_heading("4. Interatividade e Filtragem", level=1)

doc.add_heading("Filtros Dinâmicos", level=2)
doc.add_paragraph(
    "Na página Perfis de Usuários, implementamos filtros por faixa etária, permitindo:"
)
doc.add_paragraph("Usuários explorar dados segmentados", style='List Bullet')
doc.add_paragraph("Identificar necessidades por faixa etária", style='List Bullet')
doc.add_paragraph("Decisão: Personalizar conteúdos informativos por idade", style='List Bullet')

doc.add_heading("Navegação em Abas", level=2)
doc.add_paragraph("Menu lateral com acesso a:", style='List Bullet')
doc.add_paragraph("Home (Dashboard)", style='List Bullet 2')
doc.add_paragraph("Perfis de Usuários (com filtros)", style='List Bullet 2')
doc.add_paragraph("Contatos Confiáveis (rede de proteção)", style='List Bullet 2')
doc.add_paragraph("Eventos SOS (incidentes)", style='List Bullet 2')
doc.add_paragraph("Conteúdo Administrativo (recursos)", style='List Bullet 2')

# 5. Aplicações para Tomada de Decisão
heading5 = doc.add_heading("5. Aplicações para Tomada de Decisão", level=1)

doc.add_heading("a) Monitoramento de Operações", level=2)
doc.add_paragraph("Dashboard exibe status atual: total de usuárias, eventos e recursos disponíveis", style='List Bullet')
doc.add_paragraph("Decisão: Redimensionar equipes de atendimento", style='List Bullet')

doc.add_heading("b) Análise de Cobertura Geográfica", level=2)
doc.add_paragraph("Gráfico de pizza mostra concentração por estado", style='List Bullet')
doc.add_paragraph("Decisão: Expandir presença em regiões com baixa cobertura", style='List Bullet')

doc.add_heading("c) Padrões de Emergência", level=2)
doc.add_paragraph("Gráfico de barras diferencia SOS padrão vs. silencioso", style='List Bullet')
doc.add_paragraph("Decisão: Ajustar protocolos de resposta", style='List Bullet')

doc.add_heading("d) Segmentação Demográfica", level=2)
doc.add_paragraph("Filtro de idade permite compreender perfil das usuárias", style='List Bullet')
doc.add_paragraph("Decisão: Desenvolver programas específicos para grupos etários", style='List Bullet')

doc.add_heading("e) Efetividade da Rede de Proteção", level=2)
doc.add_paragraph("Tabela de contatos confiáveis mostra força da rede", style='List Bullet')
doc.add_paragraph("Decisão: Incentivar cadastro de mais contatos", style='List Bullet')

# 6. Possibilidades Futuras
heading6 = doc.add_heading("6. Possibilidades Futuras de Visualização", level=1)
doc.add_paragraph("Gráfico de Linha: Evolução temporal de eventos SOS", style='List Number')
doc.add_paragraph("Mapa Geográfico: Localização de eventos via latitude/longitude", style='List Number')
doc.add_paragraph("Heatmap: Horários de maior incidência de SOS", style='List Number')
doc.add_paragraph("Relatórios Exportáveis: PDF com análises customizadas", style='List Number')
doc.add_paragraph("Alertas Automáticos: Notificações quando métricas atingem limiares", style='List Number')

# 7. Vantagens do Streamlit
heading7 = doc.add_heading("7. Vantagens da Abordagem com Streamlit", level=1)
table = doc.add_table(rows=6, cols=2)
table.style = 'Light Grid Accent 1'

# Header
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Aspecto'
hdr_cells[1].text = 'Benefício'

# Dados
data = [
    ('Rapidez', 'Análises criadas em minutos, não semanas'),
    ('Interatividade', 'Usuários exploram dados, não recebem reports fixos'),
    ('Acessibilidade', 'Interface web, acesso de qualquer dispositivo'),
    ('Custo-Benefício', 'Solução open-source, escalável'),
    ('Prototipagem', 'Fácil ajustar visualizações conforme feedback')
]

for i, (aspecto, beneficio) in enumerate(data, 1):
    row_cells = table.rows[i].cells
    row_cells[0].text = aspecto
    row_cells[1].text = beneficio

# 8. Conclusão
doc.add_paragraph()
heading8 = doc.add_heading("8. Conclusão", level=1)
doc.add_paragraph(
    "No projeto Se Cuida Mulher, o Streamlit funciona como plataforma de inteligência operacional, "
    "transformando dados brutos do Data Warehouse em insights acionáveis. Através de métricas, "
    "gráficos interativos e filtros, gestores e analistas podem:"
)
doc.add_paragraph("Monitorar saúde da operação em tempo real", style='List Bullet')
doc.add_paragraph("Identificar padrões e anomalias", style='List Bullet')
doc.add_paragraph("Tomar decisões baseadas em dados", style='List Bullet')
doc.add_paragraph("Comunicar resultados de forma visual e clara", style='List Bullet')

doc.add_paragraph()
doc.add_paragraph(
    "A combinação de banco SQLite + Streamlit cria um ecossistema ágil de análise, "
    "ideal para projetos de impacto social como este."
)

# Salvar documento
doc.save('Analise_Data_Warehouse_Streamlit_Se_Cuida_Mulher.docx')
print("Documento Word criado com sucesso!")
print("Arquivo: Analise_Data_Warehouse_Streamlit_Se_Cuida_Mulher.docx")