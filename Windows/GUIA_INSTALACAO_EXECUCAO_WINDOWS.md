# 📋 Guia Completo: Instalação e Execução do Analisador de Desempenho Windows

**Data:** 27 de maio de 2026  
**Sistema:** Windows (10, 11, Server 2019+)  
**Versão do Script:** 1.0

---

## 📑 Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Verificar Python](#verificar-python)
3. [Instalar Python (se necessário)](#instalar-python-se-necessário)
4. [Instalar Dependências](#instalar-dependências)
5. [Executar o Script](#executar-o-script)
6. [Visualizar o Relatório](#visualizar-o-relatório)
7. [Exemplos Práticos](#exemplos-práticos)
8. [Troubleshooting](#troubleshooting)
9. [Agendamento Automático](#agendamento-automático)

---

## 🔍 Pré-requisitos

Antes de começar, você precisa de:

- ✅ Windows 10, 11 ou Server 2019+
- ✅ Python 3.6 ou superior
- ✅ Acesso ao Prompt de Comando ou PowerShell
- ✅ Permissões de administrador (recomendado para dados completos)
- ✅ Arquivo do script: `relatorio_desempenho_windows.py`

### Requisitos Mínimos de Sistema

- **RAM:** 512 MB
- **Espaço em disco:** 100 MB livres
- **Processador:** Qualquer processador moderno

---

## 🐍 Verificar Python

### Passo 1: Abrir o Terminal

Escolha uma das opções:

#### Opção A: Prompt de Comando (CMD)
1. Pressione `⊞ Win + R`
2. Digite `cmd` e pressione **Enter**

#### Opção B: PowerShell
1. Pressione `⊞ Win + X`
2. Selecione **Windows PowerShell** ou **Windows Terminal**

#### Opção C: Pesquisa
1. Clique no ícone de pesquisa do Windows
2. Digite `cmd` ou `powershell`
3. Clique para abrir

### Passo 2: Verificar se Python está instalado

Digite o comando abaixo e pressione **Enter**:

```cmd
python --version
```

Ou tente:

```cmd
python3 --version
```

**Exemplo de saída esperada:**
```
Python 3.12.3
```

✅ Se você ver um número de versão (3.6+), Python está instalado!

### Passo 3: Se Python não foi encontrado

Se receber a mensagem **"'python' is not recognized"**, você precisa instalar Python. Veja [Instalar Python (se necessário)](#instalar-python-se-necessário).

---

## 📥 Instalar Python (se necessário)

### Opção A: Instalação via Microsoft Store (Recomendado)

1. Abra o **Microsoft Store**
2. Procure por **"Python"**
3. Clique na versão mais recente (ex: Python 3.12)
4. Clique em **"Obter"** ou **"Install"**
5. Aguarde a instalação
6. Após, reinicie o terminal

### Opção B: Instalação via site oficial (python.org)

1. Acesse [python.org](https://www.python.org/downloads/windows/)
2. Clique em **"Download Python 3.x.x"** (versão mais recente)
3. Execute o instalador `.exe` baixado
4. ⚠️ **IMPORTANTE**: Marque a opção **"Add Python to PATH"**
5. Clique em **"Install Now"**
6. Aguarde a instalação
7. Reinicie o terminal

### Opção C: Instalação via Chocolatey (se tem)

```cmd
choco install python
```

### Verificar instalação

Após instalar, abra um novo terminal e digite:

```cmd
python --version
```

Deve aparecer a versão instalada. ✅

---

## 📦 Instalar Dependências

O script utiliza a biblioteca **psutil** para coletar informações do sistema.

### Passo 1: Abrir Terminal como Administrador (Recomendado)

1. Pressione `⊞ Win + X`
2. Selecione **Windows PowerShell (Administrador)** ou **Prompt de Comando (Administrador)**
3. Clique em **"Sim"** quando perguntado

### Passo 2: Instalar psutil

Digite o comando abaixo e pressione **Enter**:

```cmd
pip install psutil
```

Ou tente:

```cmd
pip3 install psutil
```

**Saída esperada:**
```
Collecting psutil
  Downloading psutil-5.9.5-cp39-cp39-win_amd64.whl
Installing collected packages: psutil
Successfully installed psutil-5.9.5
```

✅ Se aparecer "Successfully installed", tudo está pronto!

### Passo 3: Verificar instalação

Teste com:

```cmd
python -c "import psutil; print('psutil instalado com sucesso!')"
```

Deve aparecer: **"psutil instalado com sucesso!"** ✅

### Se houver problemas

Tente os comandos abaixo em ordem:

```cmd
python -m pip install --upgrade pip
python -m pip install psutil
```

---

## 🚀 Executar o Script

### Preparação

Primeiro, localize onde você salvou o arquivo `relatorio_desempenho_windows.py`.

Exemplos comuns:
- `C:\Users\Usuario\Documents\relatorio_desempenho_windows.py`
- `C:\Users\Usuario\Downloads\relatorio_desempenho_windows.py`

### Passo 1: Abrir Terminal no diretório do script

#### Opção A: Via PowerShell

1. Abra o PowerShell
2. Use o comando `cd` para navegar:

```powershell
cd C:\Users\Usuario\Documents
```

(Substitua `Usuario` pelo seu nome de usuário)

#### Opção B: Click direito no Explorador de Arquivos

1. Navegue até a pasta com o script
2. Clique direito em espaço vazio
3. Selecione **"Abrir PowerShell aqui"** ou **"Abrir prompt de comando aqui"**

#### Opção C: Copiar caminho completo

```cmd
python "C:\Users\Usuario\Documents\relatorio_desempenho_windows.py"
```

### Passo 2: Executar o script (Uso Básico)

Abra o terminal no diretório do script e execute:

```cmd
python relatorio_desempenho_windows.py
```

Ou com o caminho completo:

```cmd
python "C:\Users\Usuario\Documents\relatorio_desempenho_windows.py"
```

**Tempo de execução:** 5-15 segundos

**Saída esperada:**
```
🔍 Verificando Sistema Operacional...
📊 Coletando informações do sistema...
⚙️  Analisando CPU...
💾 Analisando Memória...
💿 Analisando Disco...
🌐 Coletando informações de Rede...
📈 Analisando Processos...
⚠️  Lendo Eventos do Sistema...
🔧 Verificando Serviços...
🎨 Gerando Relatório em HTML...

✅ Relatório gerado com sucesso!
📁 Arquivo: relatorio_windows.html
📍 Caminho: C:\Users\Usuario\Documents\relatorio_windows.html
```

### Passo 3: Executar com nome de arquivo customizado

```cmd
python relatorio_desempenho_windows.py C:\Users\Usuario\Documents\meu_relatorio.html
```

Ou com data:

```powershell
python relatorio_desempenho_windows.py "relatorio_$(Get-Date -Format 'yyyyMMdd_HHmmss').html"
```

### Passo 4: Executar como Administrador (para dados completos)

Para ler todos os eventos do sistema, execute como administrador:

1. Clique direito no PowerShell/CMD
2. Selecione **"Executar como administrador"**
3. Execute o script

Ou use PowerShell diretamente:

```powershell
Start-Process python -ArgumentList "relatorio_desempenho_windows.py" -Verb RunAs
```

---

## 👁️ Visualizar o Relatório

### Opção 1: Clique duplo no arquivo HTML

1. Abra o **Explorador de Arquivos**
2. Navegue até a pasta onde salvou o relatório
3. Procure por `relatorio_windows.html`
4. Clique duas vezes para abrir no navegador padrão

### Opção 2: Abrir via terminal

```cmd
start relatorio_windows.html
```

Ou com caminho completo:

```cmd
start "C:\Users\Usuario\Documents\relatorio_windows.html"
```

### Opção 3: Abrir com navegador específico

```cmd
microsoft-edge relatorio_windows.html
```

```cmd
chrome relatorio_windows.html
```

```cmd
firefox relatorio_windows.html
```

### Opção 4: Copiar URL no navegador

1. Abra seu navegador favorito (Edge, Chrome, Firefox)
2. Pressione `Ctrl + L` para ir à barra de endereço
3. Cole: `file:///C:/Users/Usuario/Documents/relatorio_windows.html`
4. Pressione **Enter**

---

## 💡 Exemplos Práticos

### Exemplo 1: Gerar e abrir relatório em uma linha (PowerShell)

```powershell
python relatorio_desempenho_windows.py; start relatorio_windows.html
```

### Exemplo 2: Gerar relatório com timestamp

```powershell
$data = Get-Date -Format "yyyyMMdd_HHmmss"
python "relatorio_desempenho_windows.py" "relatorio_$data.html"
```

### Exemplo 3: Criar pasta e gerar relatório

```powershell
New-Item -ItemType Directory -Force -Path "C:\Relatorios" | Out-Null
python "relatorio_desempenho_windows.py" "C:\Relatorios\relatorio_sistema.html"
```

### Exemplo 4: Gerar múltiplos relatórios

```powershell
for ($i=1; $i -le 3; $i++) {
    Write-Host "Gerando relatório $i..."
    python "relatorio_desempenho_windows.py" "relatorio_$i.html"
    Start-Sleep -Seconds 5
}
```

### Exemplo 5: Gerar e salvar em pasta específica com abertura

```powershell
$pasta = "C:\Users\$env:USERNAME\Documents\Relatorios"
New-Item -ItemType Directory -Force -Path $pasta | Out-Null
python "relatorio_desempenho_windows.py" "$pasta\relatorio_sistema.html"
Start-Process "$pasta\relatorio_sistema.html"
```

---

## 🐛 Troubleshooting

### ❌ Problema: "Python não reconhecido"

**Mensagem de erro:**
```
'python' is not recognized as an internal or external command
```

**Solução:**

1. Reinstale Python e **marque "Add Python to PATH"**
2. Reinicie o computador
3. Tente novamente

Ou use o caminho completo:

```cmd
C:\Users\Usuario\AppData\Local\Programs\Python\Python312\python.exe relatorio_desempenho_windows.py
```

---

### ❌ Problema: "Módulo psutil não encontrado"

**Mensagem de erro:**
```
ModuleNotFoundError: No module named 'psutil'
```

**Solução:**

```cmd
pip install --upgrade pip
pip install psutil
```

Se não funcionar:

```cmd
python -m pip install psutil
```

---

### ❌ Problema: "Permissão negada"

**Mensagem de erro:**
```
PermissionError: [Errno 13] Permission denied
```

**Solução:**

Execute o script como administrador:

1. Clique direito no PowerShell/CMD
2. Selecione **"Executar como administrador"**
3. Execute o script

---

### ❌ Problema: "Arquivo não encontrado"

**Mensagem de erro:**
```
FileNotFoundError: [Errno 2] No such file or directory
```

**Solução:**

1. Verifique se o arquivo `relatorio_desempenho_windows.py` existe
2. Use o caminho completo:

```cmd
python "C:\caminho\completo\relatorio_desempenho_windows.py"
```

3. Verifique o caminho com:

```powershell
Get-ChildItem -Path "C:\Users\Usuario\Documents" -Filter "relatorio*.py"
```

---

### ❌ Problema: "Script executa mas para no meio"

**Possível causa:** Permissão de leitura de eventos do Windows

**Solução:**

Execute como administrador:

```powershell
Start-Process python -ArgumentList 'relatorio_desempenho_windows.py' -Verb RunAs
```

---

### ❌ Problema: "Relatório HTML branco ou vazio"

**Possível causa:** Erro ao gerar o arquivo

**Solução:**

1. Verifique se há espaço em disco
2. Tente salvar em outra pasta:

```cmd
python relatorio_desempenho_windows.py "C:\Temp\relatorio.html"
```

3. Execute como administrador

---

## 📅 Agendamento Automático (Tarefas Agendadas)

### Agendar relatório diário via Task Scheduler

1. Pressione `⊞ Win + R`
2. Digite `taskschd.msc` e pressione **Enter**
3. No painel direito, clique em **"Criar Tarefa Básica"**
4. Preencha o formulário:
   - **Nome:** "Relatório de Desempenho Diário"
   - **Descrição:** "Gera relatório de desempenho do sistema diariamente"
   - Clique **"Próximo"**

5. **Gatilho:**
   - Selecione "Diário"
   - Defina hora desejada (ex: 9:00 AM)
   - Clique **"Próximo"**

6. **Ação:**
   - Selecione "Iniciar um programa"
   - **Programa:** `python`
   - **Argumentos:** `relatorio_desempenho_windows.py C:\Relatorios\relatorio_$(date).html`
   - **Iniciar em:** `C:\Users\Usuario\Documents`
   - Clique **"Próximo"**

7. Clique **"Concluir"**

### Ou via PowerShell (linha de comando)

```powershell
# Criar tarefa agendada
$acao = New-ScheduledTaskAction -Execute 'python' -Argument 'relatorio_desempenho_windows.py' -WorkingDirectory 'C:\Users\Usuario\Documents'
$gatilho = New-ScheduledTaskTrigger -Daily -At 9am
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -RunLevel Highest
Register-ScheduledTask -Action $acao -Trigger $gatilho -Principal $principal -TaskName "RelatorioDesempenho" -Description "Gera relatório de desempenho diário"
```

---

## ✅ Verificação Final

Você está pronto quando:

- ✅ Python 3.6+ está instalado (`python --version` funciona)
- ✅ psutil está instalado (`python -c "import psutil"` não dá erro)
- ✅ Arquivo `relatorio_desempenho_windows.py` existe
- ✅ Pode executar: `python relatorio_desempenho_windows.py`
- ✅ Arquivo HTML foi criado: `relatorio_windows.html`
- ✅ Relatório abre no navegador

---

## 📊 O que o Relatório Mostra

### 1️⃣ Informações do Sistema
- Windows Version
- Build do Windows
- Arquitetura (32 ou 64 bits)
- Nome do Computador
- Usuário Logado
- Tempo de atividade (Uptime)

### 2️⃣ Processador (CPU)
- Uso atual em %
- Cores físicos
- Threads lógicas
- Frequência do processador

### 3️⃣ Memória
- Uso de RAM com gráfico
- Total de RAM
- RAM disponível
- Uso de Página (SWAP)

### 4️⃣ Armazenamento
- Todas as unidades (C:, D:, etc.)
- Espaço livre/usado
- Percentual de uso
- Alertas visuais

### 5️⃣ Rede
- Bytes enviados/recebidos
- Pacotes processados
- Interfaces de rede
- Erros detectados

### 6️⃣ Processos
- Top 10 por CPU
- Top 10 por memória
- PID e nomes

### 7️⃣ Eventos e Serviços
- Erros do Event Viewer
- Serviços parados
- Últimos eventos críticos

---

## 📞 Dicas Importantes

1. **Execute com privilégios de administrador para melhor resultado**
   ```powershell
   Start-Process python -ArgumentList "relatorio_desempenho_windows.py" -Verb RunAs
   ```

2. **Use nomes com data para organizar históricos**
   ```powershell
   python "relatorio_desempenho_windows.py" "relatorio_$(Get-Date -Format 'yyyy-MM-dd').html"
   ```

3. **Crie uma pasta dedicada para relatórios**
   ```powershell
   New-Item -ItemType Directory -Path "C:\Relatorios" -Force
   ```

4. **O relatório é compatível com email**
   - Pode ser enviado por email
   - Abre em qualquer navegador
   - Funciona offline

5. **Compare relatórios periodicamente**
   - Gere a cada semana
   - Identifique padrões de problemas
   - Tome ações preventivas

---

## 🎓 Resumo Rápido

### Para Iniciantes

```powershell
# 1. Abra PowerShell como Administrador

# 2. Instale psutil
pip install psutil

# 3. Navegue até a pasta
cd C:\Users\Usuario\Documents

# 4. Execute o script
python relatorio_desempenho_windows.py

# 5. Abra o relatório
start relatorio_windows.html
```

### Para Usuários Avançados

```powershell
$relatorio = "relatorio_$(Get-Date -Format 'yyyyMMdd_HHmmss').html"
& python "relatorio_desempenho_windows.py" "$relatorio" ; start $relatorio
```

---

## 📄 Arquivos Envolvidos

- **`relatorio_desempenho_windows.py`** - Script principal (~20 KB)
- **`relatorio_windows.html`** - Relatório gerado (300-500 KB)
- **`GUIA_INSTALACAO_EXECUCAO_WINDOWS.md`** - Este arquivo

---

## ✨ Conclusão

Você agora tem tudo para:

1. ✅ Instalar Python corretamente
2. ✅ Instalar as dependências necessárias
3. ✅ Executar o script de análise
4. ✅ Gerar relatórios detalhados do sistema Windows
5. ✅ Visualizar métricas de desempenho
6. ✅ Agendar execução automática

**Divirta-se analisando seu sistema Windows! 🎉**

---

**Suporte:** Se encontrar problemas, consulte a seção [Troubleshooting](#troubleshooting) acima.

**Última atualização:** 27 de maio de 2026

**Compatível com:** Windows 10, 11, Server 2019+
