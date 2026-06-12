# 🪟 Script PowerShell - Relatorio de Desempenho Windows

## Como Usar o Script .ps1 (PowerShell)

### 1️⃣ Método Rápido (Recomendado)

#### Abra PowerShell e execute:

```powershell
# Navegar até a pasta do script
cd C:\Users\Usuario\Documents

# Executar o script
.\relatorio_desempenho_windows.ps1
```

### 2️⃣ Se receber erro de permissão

Se ver a mensagem: **"não pode ser carregado porque a execução de scripts foi desabilitada"**

Execute uma única vez:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Depois execute o script normalmente:

```powershell
.\relatorio_desempenho_windows.ps1
```

### 3️⃣ Com arquivo de saída customizado

```powershell
.\relatorio_desempenho_windows.ps1 "C:\Meus Documentos\relatorio.html"
```

### 4️⃣ Com data no nome do arquivo

```powershell
$data = Get-Date -Format "yyyy-MM-dd_HHmmss"
.\relatorio_desempenho_windows.ps1 "relatorio_$data.html"
```

### 5️⃣ Executar como Administrador

```powershell
Start-Process powershell -ArgumentList "-NoExit", "-File", "$PWD\relatorio_desempenho_windows.ps1" -Verb RunAs
```

---

## 📊 O que o Script PowerShell Faz

✅ Verifica se Python está instalado  
✅ Instala automaticamente a biblioteca psutil se necessário  
✅ Detecta se está rodando como Administrador  
✅ Executa a análise do sistema  
✅ Oferece opção de abrir o relatório no navegador  
✅ Exibe mensagens coloridas e informativas  
✅ Trata erros adequadamente  

---

## 🎨 Recursos do Script

- **Cores Visuais** 🎨
  - Verde: Sucesso
  - Amarelo: Avisos
  - Vermelho: Erros
  - Ciano: Informações

- **Mensagens Clara**
  - [OK] - Operação bem-sucedida
  - [AVISO] - Atenção necessária
  - [ERRO] - Problema encontrado
  - [INFO] - Informação

- **Instalação Automática** 🔧
  - Detecta se psutil está instalado
  - Instala automaticamente se necessário
  - Sem necessidade de intervenção manual

---

## 🖱️ Exemplos de Execução

### Exemplo 1: Execução Simples
```powershell
cd C:\Users\Usuario\Documents
.\relatorio_desempenho_windows.ps1
```

**Resultado:**
- Verifica Python ✓
- Verifica psutil ✓
- Executa análise ✓
- Pergunta se deseja abrir ✓

### Exemplo 2: Com Caminho Completo
```powershell
C:\Users\Usuario\Documents\relatorio_desempenho_windows.ps1
```

### Exemplo 3: Com Arquivo Customizado
```powershell
.\relatorio_desempenho_windows.ps1 "C:\Relatorios\analise.html"
```

### Exemplo 4: Em Loop (Múltiplas Execuções)
```powershell
for ($i=1; $i -le 3; $i++) {
    Write-Host "Gerando relatório $i..."
    .\relatorio_desempenho_windows.ps1 "relatorio_$i.html"
    Start-Sleep -Seconds 5
}
```

### Exemplo 5: Com Arquivo em Desktop
```powershell
$desktop = [System.IO.Path]::Combine($env:USERPROFILE, "Desktop")
$arquivo = Join-Path $desktop "relatorio_$(Get-Date -Format 'yyyy-MM-dd').html"
.\relatorio_desempenho_windows.ps1 $arquivo
```

---

## 🔐 Políticas de Execução

### Verificar política atual
```powershell
Get-ExecutionPolicy
```

### Alterar política (caso necessário)

**Para usuário atual:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Para todos os usuários (requer Admin):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine
```

### Valores possíveis
- `RemoteSigned` - Permite scripts locais (recomendado)
- `Restricted` - Não permite nenhum script
- `Unrestricted` - Permite todos os scripts (não recomendado)

---

## 🐛 Troubleshooting

### ❌ "Não pode ser carregado porque a execução de scripts foi desabilitada"

**Solução:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### ❌ "Arquivo não encontrado"

**Solução:**
1. Certifique-se que está no diretório correto
2. Use o caminho completo:
```powershell
C:\Users\Usuario\Documents\relatorio_desempenho_windows.ps1
```

### ❌ "Python não está instalado"

**Solução:**
1. Instale Python de https://www.python.org/downloads/windows/
2. Marque "Add Python to PATH"
3. Reinicie o computador

### ❌ "Biblioteca psutil não encontrada"

**Solução automática:** O script tenta instalar automaticamente

**Solução manual:**
```powershell
pip install psutil
```

### ❌ "Falha ao instalar psutil"

**Tente:**
```powershell
python -m pip install --upgrade pip
python -m pip install psutil
```

---

## 📁 Arquivos Necessários

Para executar o script PowerShell, você precisa de:

1. **relatorio_desempenho_windows.ps1** - Este script
2. **relatorio_desempenho_windows.py** - Script Python (análise)

Ambos devem estar no mesmo diretório.

---

## 💡 Dicas Importantes

### 1. Sempre Execute como Administrador
Para análise completa do Event Viewer:
```powershell
Start-Process powershell -ArgumentList "-NoExit", "-File", "$PWD\relatorio_desempenho_windows.ps1" -Verb RunAs
```

### 2. Crie um Atalho no Desktop
1. Clique direito no Desktop
2. Novo > Atalho
3. Localização do item:
```
powershell.exe -NoExit -File "C:\Users\Usuario\Documents\relatorio_desempenho_windows.ps1"
```
4. Nome: "Relatório de Desempenho"

### 3. Agende Execução Automática
```powershell
$acao = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoExit -File "C:\Users\Usuario\Documents\relatorio_desempenho_windows.ps1"'
$gatilho = New-ScheduledTaskTrigger -Daily -At 9am
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -RunLevel Highest
Register-ScheduledTask -Action $acao -Trigger $gatilho -Principal $principal -TaskName "RelatorioDesempenho" -Description "Gera relatório diário"
```

### 4. Salvar Relatórios com Histórico
```powershell
$pasta = "C:\Relatorios"
if (!(Test-Path $pasta)) { New-Item -ItemType Directory -Path $pasta -Force }
$arquivo = Join-Path $pasta "relatorio_$(Get-Date -Format 'yyyy-MM-dd_HHmmss').html"
.\relatorio_desempenho_windows.ps1 $arquivo
```

---

## 📊 Comparação: .bat vs .ps1

| Feature | .bat | .ps1 |
|---------|------|------|
| Cores | ❌ Limitadas | ✅ Completas |
| Funções | ❌ Básicas | ✅ Avançadas |
| Erro Handling | ❌ Simples | ✅ Robusto |
| Automação | ❌ Limitada | ✅ Poderosa |
| Interface | ❌ Simples | ✅ Profissional |
| **Recomendação** | Para iniciantes | **Para todos** |

---

## ✨ Conclusão

O script PowerShell oferece:

✅ Execução simples e intuitiva  
✅ Feedback visual colorido  
✅ Instalação automática de dependências  
✅ Detecção de privilégios  
✅ Tratamento de erros profissional  
✅ Opção de abrir relatório automaticamente  

**Use este script para a melhor experiência no Windows! 🎉**

---

**Compatível com:**
- Windows 10
- Windows 11
- Windows Server 2019+
- PowerShell 5.0+

**Data:** 27 de maio de 2026
