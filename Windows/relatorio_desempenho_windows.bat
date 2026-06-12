@echo off
REM ========================================
REM Analisador de Desempenho do Sistema Windows
REM Script de Execução em Lote (Batch)
REM ========================================

setlocal enabledelayedexpansion

title Analisador de Desempenho - Windows

echo.
echo ========================================
echo   Analisador de Desempenho do Windows
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python não está instalado ou não foi adicionado ao PATH
    echo.
    echo Solução:
    echo 1. Instale Python de https://www.python.org/downloads/windows/
    echo 2. IMPORTANTE: Marque "Add Python to PATH" durante a instalação
    echo 3. Reinicie o computador
    echo.
    pause
    exit /b 1
)

echo [OK] Python detectado
python --version
echo.

REM Verificar se psutil está instalado
python -c "import psutil" >nul 2>&1
if %errorlevel% neq 0 (
    echo [AVISO] Biblioteca psutil não encontrada
    echo.
    echo Instalando psutil...
    python -m pip install psutil
    if %errorlevel% neq 0 (
        echo [ERRO] Falha ao instalar psutil
        echo.
        echo Tente manualmente:
        echo   pip install psutil
        echo.
        pause
        exit /b 1
    )
    echo [OK] psutil instalado com sucesso
    echo.
)

echo [OK] Todas as dependências estão instaladas
echo.

REM Definir arquivo de saída
if "%1"=="" (
    set ARQUIVO_SAIDA=relatorio_windows.html
) else (
    set ARQUIVO_SAIDA=%1
)

echo ========================================
echo Executando análise...
echo ========================================
echo.

REM Executar o script Python
python "relatorio_desempenho_windows.py" "!ARQUIVO_SAIDA!"

if %errorlevel% neq 0 (
    echo.
    echo [ERRO] Falha ao executar o script
    pause
    exit /b 1
)

echo.
echo ========================================
echo Análise concluída com sucesso!
echo ========================================
echo.
echo Arquivo: !ARQUIVO_SAIDA!
echo.

REM Perguntar se deseja abrir o relatório
set /p ABRIR="Deseja abrir o relatório? (S/N): "
if /i "%ABRIR%"=="S" (
    start "" "!ARQUIVO_SAIDA!"
)

echo.
pause
