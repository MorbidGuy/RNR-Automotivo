@echo off
:: Garante que o script rode na pasta onde ele esta salvo
cd /d %~dp0
title Sistema Jump Car - Inicializador

:: 1. Verificacao Real do Python (Evita o falso positivo da Windows Store)
python -c "exit()" >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python nao detectado. Iniciando instalacao automatica via Winget...
    where winget >nul 2>&1
    if %errorlevel% neq 0 (
        echo [ERRO] Winget nao encontrado. Instale o Python manualmente em python.org
        pause
        exit
    )
    echo Instalando Python 3.11... Aguarde.
    winget install --id Python.Python.3.11 --exact --silent --accept-package-agreements --accept-source-agreements
    echo.
    echo [OK] Python instalado! REINICIE este arquivo .bat para carregar as mudancas.
    pause
    exit
)

:: 2. Gerenciamento do Ambiente e Dependencias
:: Se a pasta .venv nao existe, significa que e a primeira execucao ou foi deletada
if not exist ".venv" (
    echo [>] Criando ambiente isolado e instalando bibliotecas...
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo [ERRO] Falha ao criar ambiente virtual. Rode como Administrador se necessario.
        pause
        exit
    )
)

:: Verificacao de Dependencias: Garante que o Streamlit esta instalado no venv antes de rodar
".venv\Scripts\python.exe" -m streamlit --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [>] Instalando bibliotecas necessarias no ambiente isolado...
    ".venv\Scripts\python.exe" -m pip install --upgrade pip --quiet
    if exist "requirements.txt" (
        ".venv\Scripts\python.exe" -m pip install -r requirements.txt --quiet
    ) else (
        ".venv\Scripts\python.exe" -m pip install streamlit pandas fpdf2 --quiet
    )
)
cls

:: 3. Execucao do Sistema
echo [OK] Iniciando o Sistema...
".venv\Scripts\python.exe" -m streamlit run app.py

:: Se o Streamlit der erro, a janela nao fecha sozinha para voce ler o log
if %errorlevel% neq 0 (
    echo.
    echo [!] Ocorreu um erro ao rodar o sistema. Verifique as mensagens acima.
    pause
)