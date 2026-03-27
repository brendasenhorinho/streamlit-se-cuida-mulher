from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Criar documento
doc = Document()

# Título
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.add_run("GUIA DE SETUP")
title_run.font.size = Pt(20)
title_run.font.bold = True
title_run.font.color.rgb = RGBColor(0, 51, 102)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_run = subtitle.add_run("Projeto Se Cuida Mulher")
subtitle_run.font.size = Pt(14)
subtitle_run.font.italic = True

doc.add_paragraph()

# Pré-requisito
doc.add_heading("PRÉ-REQUISITO", level=1)
p = doc.add_paragraph()
p.add_run("Python 3.11 ou superior").bold = True
doc.add_paragraph("Baixar em: https://www.python.org/downloads/", style='List Bullet')
doc.add_paragraph("⚠️ IMPORTANTE: Marcar 'Add Python to PATH' durante instalação", style='List Bullet')

doc.add_paragraph()

# Opção 1: SETUP Automático
doc.add_heading("OPÇÃO 1: SETUP AUTOMÁTICO (Recomendado)", level=1)
doc.add_paragraph("Mais fácil e rápido!")
doc.add_paragraph()
doc.add_paragraph("1. Clique duas vezes no arquivo: SETUP.bat", style='List Number')
doc.add_paragraph("2. Aguarde o processo completar (2-3 minutos)", style='List Number')
doc.add_paragraph("3. O navegador abrirá automaticamente em http://localhost:8501", style='List Number')
doc.add_paragraph("4. Dashboard carregará com todos os dados", style='List Number')

doc.add_paragraph()

# Opção 2: SETUP Manual
doc.add_heading("OPÇÃO 2: SETUP MANUAL", level=1)
doc.add_paragraph("Para usuários que preferem controlar cada passo:")

doc.add_heading("Passo 1: Abrir Terminal", level=2)
doc.add_paragraph("Clique com botão direito na pasta do projeto → Abrir Terminal / PowerShell")

doc.add_heading("Passo 2: Comando 1 - Criar Ambiente Virtual", level=2)
doc.add_paragraph("Digite no terminal:")
p = doc.add_paragraph("python -m venv .venv")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)

doc.add_heading("Passo 3: Comando 2 - Ativar Ambiente Virtual", level=2)
p = doc.add_paragraph(".venv\\Scripts\\activate")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)
doc.add_paragraph("✓ Se funcionou, verá (.venv) no terminal")

doc.add_heading("Passo 4: Comando 3 - Instalar Dependências", level=2)
p = doc.add_paragraph("pip install -r requirements.txt")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)

doc.add_heading("Passo 5: Comando 4 - Criar Banco de Dados", level=2)
p = doc.add_paragraph("python create_db.py")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)

doc.add_heading("Passo 6: Comando 5 - Carregar Dados", level=2)
p = doc.add_paragraph("python populate_db.py")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)

doc.add_heading("Passo 7: Comando 6 - RODAR O APP", level=2)
p = doc.add_paragraph("streamlit run app.py")
p.style = 'List Bullet'
p_format = p.paragraph_format
p_format.left_indent = Inches(0.5)
doc.add_paragraph("Navegador abrirá em http://localhost:8501")

doc.add_paragraph()

# Próximas vezes
doc.add_heading("PRÓXIMAS VEZES", level=1)
doc.add_paragraph("Você pode usar: ").bold = True
doc.add_paragraph("Clique duplo: EXECUTAR.bat", style='List Bullet')
doc.add_paragraph("OU digite no terminal:", style='List Bullet')
doc.add_paragraph(".venv\\Scripts\\activate", style='List Bullet 2')
doc.add_paragraph("streamlit run app.py", style='List Bullet 2')

doc.add_paragraph()

# Verificação
doc.add_heading("VERIFICAÇÃO: O APP ESTÁ RODANDO SE...", level=1)
doc.add_paragraph("✓ Navegador abreu em http://localhost:8501", style='List Bullet')
doc.add_paragraph("✓ Vê "Home" no menu lateral", style='List Bullet')
doc.add_paragraph("✓ Dashboard mostra 4 cards com números", style='List Bullet')
doc.add_paragraph("✓ Existem gráficos de barras e pizza", style='List Bullet')

doc.add_paragraph()

# Parar
doc.add_heading("COMO PARAR O APP", level=1)
doc.add_paragraph("Pressione no terminal: Ctrl + C")

doc.add_paragraph()

# Troubleshooting
doc.add_heading("PROBLEMAS COMUNS", level=1)

doc.add_heading("Python não encontrado", level=2)
doc.add_paragraph("→ Reinicie o computador após instalar Python")
doc.add_paragraph("→ Certifique-se que marcou 'Add Python to PATH'")

doc.add_heading("ModuleNotFoundError", level=2)
doc.add_paragraph("→ Pode estar fora do ambiente virtual")
doc.add_paragraph("→ Execute: .venv\\Scripts\\activate")

doc.add_heading("Porta 8501 já em uso", level=2)
doc.add_paragraph("→ Pressione Ctrl + C")
doc.add_paragraph("→ Aguarde 10 segundos")
doc.add_paragraph("→ Execute novamente: streamlit run app.py")

doc.add_paragraph()

# Estrutura
doc.add_heading("ESTRUTURA DA PASTA", level=1)
p = doc.add_paragraph("""app.py - Aplicação principal
create_db.py - Cria banco de dados
populate_db.py - Carrega dados
SETUP.bat - Setup automático
EXECUTAR.bat - Executar app
requirements.txt - Dependências
se_cuida_mulher.db - Banco de dados (criado)
.venv/ - Ambiente virtual (criado)""")
p.style = 'List Bullet'

doc.add_paragraph()

# Rodapé
doc.add_paragraph()
footer = doc.add_paragraph()
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer_run = footer.add_run("Para mais detalhes, leia GUIA_SETUP.md")
footer_run.font.size = Pt(10)
footer_run.font.italic = True

# Salvar
doc.save('GUIA_SETUP_COLEGA.docx')
print("Documento GUIA_SETUP_COLEGA.docx criado com sucesso!")