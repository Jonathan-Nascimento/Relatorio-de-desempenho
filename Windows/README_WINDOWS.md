# 📊 Analisador de Desempenho do Sistema Windows

Script Python para análise completa de desempenho do sistema Windows com geração de relatório em HTML.

## ✨ Funcionalidades

✅ **Verificação do Sistema Operacional** - Valida se está rodando em Windows
✅ **Análise de CPU** - Uso, cores, threads, frequência
✅ **Análise de Memória** - RAM e Página (SWAP), total, usado e disponível
✅ **Análise de Disco** - Todas as unidades com espaço livre/usado
✅ **Análise de Rede** - Tráfego, pacotes, interfaces e erros
✅ **Monitoramento de Processos** - Top 10 por CPU e memória
✅ **Leitura de Eventos** - Extrai erros do Event Viewer (Registro de Eventos)
✅ **Status de Serviços** - Identifica serviços parados
✅ **Relatório em HTML** - Interface visual profissional e responsiva

## 📋 Requisitos

- **Windows** 10, 11 ou Server 2019+
- **Python** 3.6+
- **Bibliotecas:** `psutil`
- **PowerShell** (para análise completa de eventos)
- **Acesso de administrador** (recomendado)

## 🚀 Instalação Rápida

### 1. Verificar Python
```cmd
python --version
```

Se não funcionar, [instale Python](https://www.python.org/downloads/windows/) e marque "Add Python to PATH".

### 2. Instalar Dependências
Abra PowerShell como Administrador e execute:
```powershell
pip install psutil
```

### 3. Executar o Script
```cmd
python relatorio_desempenho_windows.py
```

### 4. Visualizar Relatório
```cmd
start relatorio_windows.html
```

---

## 💻 Uso

### Uso Básico
```cmd
python relatorio_desempenho_windows.py
```
Gera: `relatorio_windows.html` (no diretório atual)

### Especificar arquivo de saída
```cmd
python relatorio_desempenho_windows.py C:\Users\Usuario\Documents\relatorio.html
```

### Executar como Administrador
```powershell
Start-Process python -ArgumentList "relatorio_desempenho_windows.py" -Verb RunAs
```

### Via PowerShell com Timestamp
```powershell
python "relatorio_desempenho_windows.py" "relatorio_$(Get-Date -Format 'yyyyMMdd_HHmmss').html"
```

---

## 📂 Estrutura do Relatório

O HTML gerado contém:

### 1. **Informações do Sistema**
- Sistema Operacional
- Versão Windows
- Build number
- Arquitetura (32/64 bits)
- Nome do computador
- Usuário logado
- Uptime

### 2. **Processador (CPU)**
- Uso atual com gráfico visual
- Cores físicos e threads lógicas
- Frequência de clock
- Análise por core

### 3. **Memória**
- Uso de RAM com gráfico
- Total de RAM instalada
- RAM disponível
- Uso de Página (SWAP)

### 4. **Armazenamento**
- Tabela com todas as unidades (C:, D:, etc.)
- Espaço livre/usado por unidade
- Percentual de uso com alertas visuais
- Tipo de sistema de arquivos

### 5. **Rede**
- Bytes enviados/recebidos
- Pacotes processados
- Número de interfaces ativas
- Interfaces ativas
- Erros e descartes detectados

### 6. **Processos**
- Top 10 processos por CPU
- Top 10 processos por memória
- PID e nome de cada processo

### 7. **Eventos do Sistema**
- Erros do Event Viewer (Registro de Eventos)
- Avisos críticos
- Últimos 5 eventos importantes
- Requer execução como administrador

### 8. **Serviços Windows**
- Número de serviços parados
- Lista dos primeiros 10 serviços parados

---

## 🎨 Recursos do Relatório HTML

- **Responsivo** - Funciona em desktop, tablet e mobile
- **Visual Moderno** - Gradientes Windows (azul e verde), cores e animações
- **Gráficos de Barras** - Visualização de uso percentual com transições
- **Código Colorido** - Indica status (verde=OK, amarelo=aviso, vermelho=erro)
- **Tabelas Interativas** - Com efeitos hover
- **Exportável** - Pode ser salvo, compartilhado ou impresso
- **Tema Windows** - Cores inspiradas no design do Windows 10/11

---

## 🔍 Exemplos de Uso

### Gerar e abrir relatório automaticamente
```powershell
python relatorio_desempenho_windows.py; start relatorio_windows.html
```

### Salvar em pasta específica
```powershell
python "relatorio_desempenho_windows.py" "C:\Users\$env:USERNAME\Documents\relatorio_$(Get-Date -Format 'yyyy-MM-dd').html"
```

### Criar pasta e gerar relatório
```powershell
New-Item -ItemType Directory -Force -Path "C:\Relatorios"
python "relatorio_desempenho_windows.py" "C:\Relatorios\relatorio_sistema.html"
```

### Agendar via Task Scheduler
Veja a seção "Agendamento Automático" no guia de instalação.

### Executar com privilégios elevados
```powershell
Start-Process python -ArgumentList "relatorio_desempenho_windows.py" -Verb RunAs
```

---

## ⚙️ Personalização

Você pode modificar o script para:

- Alterar cores do relatório (procure por `#0078d4`, `#107c10`)
- Incluir mais eventos do Event Viewer
- Adicionar análise de outros serviços
- Exportar dados em JSON

---

## 🐛 Troubleshooting

### "Python não reconhecido"
```powershell
# Solução 1: Reinstale Python e marque "Add to PATH"
# Solução 2: Use o caminho completo
C:\Users\Usuario\AppData\Local\Programs\Python\Python312\python.exe relatorio_desempenho_windows.py
```

### "Módulo psutil não encontrado"
```powershell
pip install --upgrade pip
pip install psutil
```

### "Permissão negada"
Execute como administrador:
```powershell
Start-Process python -ArgumentList "relatorio_desempenho_windows.py" -Verb RunAs
```

### "Arquivo não salvo"
Tente outra pasta:
```powershell
python "relatorio_desempenho_windows.py" "C:\Temp\relatorio.html"
```

### "PowerShell não funciona"
Verifique se está ativada a política de execução:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📊 Interpretando o Relatório

| Indicador | Verde (OK) | Amarelo (Aviso) | Vermelho (Erro) |
|-----------|-----------|-----------------|-----------------|
| CPU | < 80% | 80-95% | > 95% |
| RAM | < 80% | 80-95% | > 95% |
| Disco | < 80% | 80-95% | > 95% |
| Eventos | 0 | 1-5 | > 5 |

---

## 📝 Saída Console

O script exibe progresso durante a execução:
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

---

## 🔐 Segurança

- Script não requer internet
- Não coleta dados de rede externa
- Apenas lê informações locais do Windows
- Eventos são analisados apenas localmente
- Arquivo HTML é gerado localmente
- Compatível com políticas corporativas

---

## 📄 Licença

Livre para uso pessoal e comercial.

---

## 🤝 Suporte

Dúvidas ou sugestões? O script inclui comentários detalhados no código.

Para mais informações, consulte o guia completo: `GUIA_INSTALACAO_EXECUCAO_WINDOWS.md`

---

## 🔄 Diferenças entre Windows e Linux

| Feature | Windows | Linux |
|---------|---------|-------|
| Logs | Event Viewer | /var/log/* |
| Serviços | Services | systemd |
| Permissões | Run as Admin | sudo |
| Python | Add to PATH | python3 |
| Agendamento | Task Scheduler | cron |

---

**Criado em:** 27/05/2026
**Compatibilidade:** Windows 10, 11, Server 2019+
**Python:** 3.6+
**Dependências:** psutil

---

**Versão do Script:** 1.0  
**Status:** Pronto para produção ✅
