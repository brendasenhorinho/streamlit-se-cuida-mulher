# 📋 Guia de Setup - Projeto Se Cuida Mulher

Este guia orienta você passo a passo para configurar e rodar o projeto localmente.

---

## 📦 O Que Você Precisa Baixar

1. **Pasta do Projeto**
   - Baixe toda a pasta: `projeto-db-se-cuida-mulher`
   - Salve em um local seguro, ex: `C:\Users\SeuUsuario\OneDrive\Documentos\`

2. **Python 3.11+**
   - Baixe em: https://www.python.org/downloads/
   - Recomendado: Python 3.11.x ou mais recente
   - ⚠️ **IMPORTANTE**: Durante a instalação, marque "Add Python to PATH"

3. **Git (Opcional, mas recomendado)**
   - Para clonar repositórios
   - Baixe em: https://git-scm.com/download/win

---

## 📁 Estrutura do Projeto

Após baixar, sua pasta deve ter esta estrutura:

```
projeto-db-se-cuida-mulher/
├── app.py                          # Aplicação principal Streamlit
├── create_db.py                    # Script para criar banco de dados
├── populate_db.py                  # Script para popular com dados fictícios
├── gerar_word.py                   # Script para gerar análise em Word
├── schema_sqlite.sql               # Esquema das tabelas
├── requirements.txt                # Dependências Python
├── README.md                        # Documentação básica
├── GUIA_SETUP.md                   # Este arquivo
├── se_cuida_mulher.db              # Banco de dados SQLite (gerado)
└── .venv/                          # Ambiente virtual (será criado)
```

---

## 🚀 Passo a Passo para Configurar

### **Passo 1: Abra o Terminal/PowerShell**
- Pressione `Win + R`
- Digite `powershell` e pressione Enter
- Ou clique em "Terminal" na pasta do projeto

### **Passo 2: Navegue até a Pasta do Projeto**

```powershell
cd "C:\Users\SeuUsuario\OneDrive\Documentos\projeto-db-se-cuida-mulher"
```

⚠️ **Substitua `SeuUsuario` pelo seu username do Windows**

Verifique se está no lugar certo:
```powershell
dir
```
Devem aparecer os arquivos: `app.py`, `create_db.py`, etc.

### **Passo 3: Criar Ambiente Virtual**

```powershell
python -m venv .venv
```

Aguarde alguns segundos até completar.

### **Passo 4: Ativar o Ambiente Virtual**

```powershell
.venv\Scripts\activate
```

✅ Se funcionou, você verá `(.venv)` no início da linha do terminal.

### **Passo 5: Installar Dependências**

```powershell
pip install -r requirements.txt
```

Será instalado:
- `streamlit` (framework web)
- `pandas` (manipulação de dados)
- `altair` (gráficos)
- `python-dateutil` (cálculo de datas)
- `python-docx` (geração de documentos Word)

Aguarde completar (pode levar 2-3 minutos).

### **Passo 6: Criar o Banco de Dados SQLite**

```powershell
python create_db.py
```

Resultado esperado:
```
Banco de dados SQLite criado com sucesso!
```

Um arquivo `se_cuida_mulher.db` será criado na pasta.

### **Passo 7: Popular o Banco com Dados de Teste**

```powershell
python populate_db.py
```

Resultado esperado:
```
Dados fictícios inseridos com sucesso!
```

Agora o banco tem dados de exemplo para apresentação.

### **Passo 8: Executar o Aplicativo Streamlit**

```powershell
streamlit run app.py
```

Resultado esperado:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
```

O navegador deve abrir automaticamente. Se não abrir, copie e cole `http://localhost:8501` na barra do navegador.

---

## ✅ Verificando se Está Funcionando

### Tela Home (Dashboard)
Você deve ver:
- 4 cards com métricas (Total de Perfis, Contatos, etc.)
- 2 tabelas (Eventos SOS por Tipo, Perfis por Estado)
- 2 gráficos (Barras de Eventos SOS, Pizza de Distribuição Geográfica)

### Menu Lateral
Você deve ver as opções:
- ✓ Home
- ✓ Perfis de Usuários
- ✓ Contatos Confiáveis
- ✓ Eventos SOS
- ✓ Conteúdo Administrativo

### Página "Perfis de Usuários"
Você deve ver:
- 2 sliders para filtrar por idade
- Lista de 5 perfis com a coluna "idade"

---

## ⏹️ Como Parar a Execução

No terminal, pressione: `Ctrl + C`

---

## 🔄 Próximas Vezes (Mais Rápido)

Depois da primeira configuração, nas próximas vezes é mais rápido:

```powershell
# 1. Navegue até a pasta
cd "C:\SeuCaminho\projeto-db-se-cuida-mulher"

# 2. Ative o ambiente virtual
.venv\Scripts\activate

# 3. Execute o app direto
streamlit run app.py
```

---

## ❌ Possíveis Problemas e Soluções

### Erro: "python: comando não encontrado"
**Causa:** Python não está instalado ou não adicionado ao PATH.
**Solução:** 
- Reinstale Python em https://www.python.org/downloads/
- ⚠️ Marque "Add Python to PATH" durante instalação
- Reinicie o computador

### Erro: "ModuleNotFoundError: No module named 'streamlit'"
**Causa:** Ambiente virtual não ativado ou dependências não instaladas.
**Solução:**
```powershell
.venv\Scripts\activate
pip install -r requirements.txt
```

### Erro: ".venv\Scripts\activate" não funciona
**Causa:** Caminho errado ou PowerShell com restrições.
**Solução:**
```powershell
# Se estiver em CMD:
.venv\Scripts\activate.bat

# Se estiver em CMD e der erro de execução:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.venv\Scripts\activate
```

### A página não abre em http://localhost:8501
**Causa:** Porta ocupada ou Streamlit não iniciou corretamente.
**Solução:**
```powershell
# Pressione Ctrl + C para parar
# Aguarde 10 segundos
# Execute novamente:
streamlit run app.py
```

### Banco de dados não foi criado
**Causa:** Script create_db.py não foi executado.
**Solução:**
```powershell
python create_db.py
python populate_db.py
```

---

## 📋 Checklist Final

- [ ] Python 3.11+ instalado
- [ ] Pasta do projeto baixada
- [ ] Terminal aberto na pasta do projeto
- [ ] Ambiente virtual criado (`.venv` pasta existe)
- [ ] Ambiente virtual ativado (`(.venv)` aparece no terminal)
- [ ] Dependências instaladas (nenhum erro com `pip install -r requirements.txt`)
- [ ] Banco de dados criado (`se_cuida_mulher.db` existe)
- [ ] Dados carregados (script `populate_db.py` executado)
- [ ] Streamlit rodando (`streamlit run app.py` sem erros)
- [ ] Navegador abriu em `http://localhost:8501`
- [ ] Dashboard carrega com dados e gráficos

---

## 📞 Suporte

Se algo não funcionar:
1. Verifique se segue exatamente os passos acima
2. Copie o erro completo que aparece no terminal
3. Procure a solução na seção "Possíveis Problemas"
4. Se persistir, procure ajuda com o erro específico

---

## 📚 Documentação Adicional

- **README.md**: Informações gerais do projeto
- **Arquivo Word**: Análise técnica da solução (gerado via `gerar_word.py`)
- **Código**: Bem comentado em `app.py`

---

**Bom projeto! 🎓**