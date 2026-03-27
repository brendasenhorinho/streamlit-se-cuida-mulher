@echo off
REM ====================================================
REM Script para Executar o App - Se Cuida Mulher
REM Use este arquivo nas proximas vezes!
REM ====================================================

echo.
echo ========================================
echo   INICIANDO SE CUIDA MULHER
echo ========================================
echo.

REM Ativar ambiente virtual
call .venv\Scripts\activate.bat

REM Iniciar o app
streamlit run app.py

pause