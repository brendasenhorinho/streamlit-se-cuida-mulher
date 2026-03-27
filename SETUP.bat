@echo off
REM ====================================================
REM Script para Setup Automático - Se Cuida Mulher
REM ====================================================
REM Para usar: Clique duas vezes neste arquivo
REM ====================================================

echo.
echo ========================================
echo   SETUP AUTOMATICO - SE CUIDA MULHER
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Baixe em: https://www.python.org/downloads/
    echo Marque "Add Python to PATH" na instalacao.
    pause
    exit /b 1
)

echo [1/5] Criando ambiente virtual...
python -m venv .venv
if %errorlevel% neq 0 (
    echo ERRO ao criar ambiente virtual!
    pause
    exit /b 1
)

echo [2/5] Ativando ambiente virtual...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERRO ao ativar ambiente virtual!
    pause
    exit /b 1
)

echo [3/5] Instalando dependencias...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERRO ao instalar dependencias!
    pause
    exit /b 1
)

echo [4/5] Criando banco de dados...
python create_db.py
if %errorlevel% neq 0 (
    echo ERRO ao criar banco de dados!
    pause
    exit /b 1
)

echo [5/5] Carregando dados de teste...
python populate_db.py
if %errorlevel% neq 0 (
    echo ERRO ao carregar dados!
    pause
    exit /b 1
)

echo.
echo ========================================
echo   SETUP COMPLETO COM SUCESSO!
echo ========================================
echo.
echo Iniciando Streamlit...
echo.

REM Iniciar o app
streamlit run app.py

pause