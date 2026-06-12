#!/usr/bin/env bash

# Script de inicialização para o relatorio_desempenho.py no Linux
# Verifica Python 3, instala psutil se necessário e executa o script Python.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_CMD="python3"
PYTHON_SCRIPT="$SCRIPT_DIR/relatorio_desempenho.py"
OUTPUT_FILE="relatorio_desempenho.html"

function echo_err() {
    echo "[ERRO] $*" >&2
}

function echo_warn() {
    echo "[AVISO] $*"
}

function echo_ok() {
    echo "[OK] $*"
}

function check_python() {
    if ! command -v "$PYTHON_CMD" >/dev/null 2>&1; then
        echo_err "Python 3 não foi encontrado. Instale Python 3 para continuar."
        echo_err "Por exemplo: sudo apt install python3 python3-pip"
        exit 1
    fi

    if ! "$PYTHON_CMD" --version >/dev/null 2>&1; then
        echo_err "Falha ao executar '$PYTHON_CMD --version'. Verifique sua instalação do Python."
        exit 1
    fi

    echo_ok "Python 3 detectado: $($PYTHON_CMD --version 2>&1)"
}

function install_psutil() {
    echo_warn "Biblioteca psutil não encontrada. Tentando instalar..."

    if "$PYTHON_CMD" -m pip install --user psutil; then
        echo_ok "psutil instalado com sucesso para o usuário atual."
        return 0
    fi

    echo_warn "Instalação de psutil com --user falhou. Tentando com sudo..."
    if command -v sudo >/dev/null 2>&1; then
        sudo "$PYTHON_CMD" -m pip install psutil
        echo_ok "psutil instalado com sudo."
        return 0
    fi

    echo_err "Não foi possível instalar psutil automaticamente."
    echo_err "Tente instalar manualmente com: $PYTHON_CMD -m pip install psutil"
    exit 1
}

function check_psutil() {
    if ! "$PYTHON_CMD" -c "import psutil" >/dev/null 2>&1; then
        install_psutil
    else
        echo_ok "psutil já está instalado."
    fi
}

function run_script() {
    if [ ! -f "$PYTHON_SCRIPT" ]; then
        echo_err "Script Python não encontrado em: $PYTHON_SCRIPT"
        exit 1
    fi

    echo_ok "Executando o script Python..."
    "$PYTHON_CMD" "$PYTHON_SCRIPT" "$OUTPUT_FILE"
}

function usage() {
    echo "Uso: $0 [arquivo_saida]"
    echo "Se não informado, o relatório será gerado em: $OUTPUT_FILE"
    exit 1
}

if [ "$#" -gt 1 ]; then
    usage
fi

if [ "$#" -eq 1 ]; then
    OUTPUT_FILE="$1"
fi

check_python
check_psutil
run_script

echo_ok "Relatório gerado com sucesso: $OUTPUT_FILE"
