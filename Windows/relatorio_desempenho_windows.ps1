# ========================================
# Analisador de Desempenho do Sistema Windows
# Script PowerShell (.ps1)
# ========================================

# Forçar codificação UTF-8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# Títulos e cores
$titulo = "Analisador de Desempenho - Windows"
$Host.UI.RawUI.WindowTitle = $titulo

# Funções de cores
function Write-Header {
    param([string]$Mensagem)
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  $Mensagem" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
}

function Write-Ok {
    param([string]$Mensagem)
    Write-Host "[OK]     $Mensagem" -ForegroundColor Green
}

function Write-Aviso {
    param([string]$Mensagem)
    Write-Host "[AVISO]  $Mensagem" -ForegroundColor Yellow
}

function Write-Erro {
    param([string]$Mensagem)
    Write-Host "[ERRO]   $Mensagem" -ForegroundColor Red
}

function Write-Info {
    param([string]$Mensagem)
    Write-Host "[INFO]   $Mensagem" -ForegroundColor Cyan
}

# Limpar tela
Clear-Host

# Exibir cabeçalho
Write-Header "Analisador de Desempenho do Windows"

# ========================================
# Verificar Python
# ========================================
Write-Info "Verificando Python..."

try {
    $pythonVersion = & python --version 2>&1
    Write-Ok "Python detectado: $pythonVersion"
} catch {
    Write-Erro "Python não está instalado ou não foi adicionado ao PATH"
    Write-Host ""
    Write-Host "Solução:" -ForegroundColor Yellow
    Write-Host "1. Instale Python de https://www.python.org/downloads/windows/" -ForegroundColor Yellow
    Write-Host "2. IMPORTANTE: Marque 'Add Python to PATH' durante a instalação" -ForegroundColor Yellow
    Write-Host "3. Reinicie o computador e tente novamente" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Pressione ENTER para sair"
    exit 1
}

Write-Host ""

# ========================================
# Verificar e instalar psutil
# ========================================
Write-Info "Verificando biblioteca psutil..."

try {
    $null = python -c "import psutil"
    Write-Ok "Biblioteca psutil já está instalada"
} catch {
    Write-Aviso "Biblioteca psutil não encontrada"
    Write-Host ""
    Write-Host "Instalando psutil..." -ForegroundColor Yellow
    
    try {
        $instalacao = & python -m pip install psutil 2>&1
        Write-Ok "Biblioteca psutil instalada com sucesso"
    } catch {
        Write-Erro "Falha ao instalar psutil"
        Write-Host ""
        Write-Host "Tente manualmente:" -ForegroundColor Yellow
        Write-Host "  pip install psutil" -ForegroundColor Yellow
        Write-Host ""
        Read-Host "Pressione ENTER para sair"
        exit 1
    }
}

Write-Host ""

# ========================================
# Verificar privilégios de administrador
# ========================================
$ehAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")

if (-not $ehAdmin) {
    Write-Aviso "O script não está sendo executado como Administrador"
    Write-Host "Recomendação: Execute como Administrador para análise completa do Event Viewer" -ForegroundColor Yellow
    Write-Host ""
}

# ========================================
# Definir arquivo de saída
# ========================================
if ($args.Count -gt 0) {
    $arquivoSaida = $args[0]
} else {
    $arquivoSaida = "relatorio_windows.html"
}

Write-Ok "Todas as dependências estão instaladas"
Write-Host ""

# ========================================
# Executar análise
# ========================================
Write-Header "Executando Análise de Desempenho"

Write-Info "Arquivo de saída: $arquivoSaida"
Write-Host ""

try {
    # Obter o caminho do diretório atual do script
    $caminhoScript = Split-Path -Parent $MyInvocation.MyCommand.Path
    $arquivoPython = Join-Path $caminhoScript "relatorio_desempenho_windows.py"
    
    # Verificar se o arquivo Python existe
    if (-not (Test-Path $arquivoPython)) {
        Write-Erro "Arquivo 'relatorio_desempenho_windows.py' não encontrado"
        Write-Host "Procurando em: $arquivoPython" -ForegroundColor Yellow
        Write-Host ""
        Read-Host "Pressione ENTER para sair"
        exit 1
    }
    
    # Executar o script Python
    & python "$arquivoPython" "$arquivoSaida"
    
    if ($LASTEXITCODE -ne 0) {
        Write-Erro "Falha ao executar o script Python"
        Write-Host ""
        Read-Host "Pressione ENTER para sair"
        exit 1
    }
    
} catch {
    Write-Erro "Erro ao executar análise: $_"
    Write-Host ""
    Read-Host "Pressione ENTER para sair"
    exit 1
}

Write-Host ""

# ========================================
# Resultado
# ========================================
Write-Header "Análise Concluída com Sucesso!"

Write-Ok "Relatório gerado: $arquivoSaida"

# Obter tamanho do arquivo
if (Test-Path $arquivoSaida) {
    $tamanho = (Get-Item $arquivoSaida).Length / 1KB
    Write-Info "Tamanho do arquivo: $([Math]::Round($tamanho, 2)) KB"
}

Write-Host ""

# ========================================
# Abrir relatório
# ========================================
$abrir = Read-Host "Deseja abrir o relatório no navegador? (S/N)"

if ($abrir -eq "S" -or $abrir -eq "s") {
    if (Test-Path $arquivoSaida) {
        Write-Info "Abrindo relatório..."
        Start-Process $arquivoSaida
        Write-Ok "Relatório aberto"
    } else {
        Write-Erro "Arquivo não encontrado"
    }
} else {
    Write-Info "Relatório salvo em: $(Get-Item $arquivoSaida | Select-Object -ExpandProperty FullName)"
}

Write-Host ""
Read-Host "Pressione ENTER para sair"
