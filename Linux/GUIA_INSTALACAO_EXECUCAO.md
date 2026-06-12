# 📋 Guia Completo: Instalação e Execução do Analisador de Desempenho Linux

**Data:** 27 de maio de 2026  
**Sistema:** Linux  
**Versão do Script:** 1.0

---

## 📑 Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Verificar Python](#verificar-python)
3. [Instalar Dependências](#instalar-dependências)
4. [Executar o Script](#executar-o-script)
5. [Visualizar o Relatório](#visualizar-o-relatório)
6. [Exemplos Práticos](#exemplos-práticos)
7. [Troubleshooting](#troubleshooting)

---

## 🔍 Pré-requisitos

Antes de começar, você precisa de:

- ✅ Linux instalado (qualquer distribuição: Ubuntu, Debian, Fedora, CentOS, etc.)
- ✅ Python 3.6 ou superior
- ✅ Acesso ao terminal/console
- ✅ Permissões para instalar pacotes
- ✅ Arquivo do script: `relatorio_desempenho.py`

### Requisitos Mínimos de Sistema

- **RAM:** 512 MB
- **Espaço em disco:** 100 MB livres
- **Processador:** Qualquer processador moderno

---

## 🐍 Verificar Python

### Passo 1: Abrir o Terminal

Abra o terminal do seu Linux. Você pode fazer isso:

- **Ubuntu/Debian:** Pressione `Ctrl + Alt + T`
- **Fedora/RHEL:** Pressione `Ctrl + Alt + T` ou procure por "Terminal"
- **Genérico:** Procure por "Terminal" no menu de aplicações

### Passo 2: Verificar versão do Python

Digite o comando abaixo e pressione **Enter**:

```bash
python3 --version
```

**Exemplo de saída:**
```
Python 3.12.3
```

Se você ver algo como `Python 3.6`, `3.8`, `3.10`, `3.11` ou superior, tudo está bem! ✅

### Passo 3: Se Python não está instalado

Se receber a mensagem **"comando não encontrado"**, instale Python:

#### Para Ubuntu/Debian:
```bash
sudo apt update
sudo apt install python3 python3-pip
```

#### Para Fedora/RHEL/CentOS:
```bash
sudo dnf install python3 python3-pip
```

#### Para Alpine Linux:
```bash
sudo apk add python3 py3-pip
```

#### Para Arch Linux:
```bash
sudo pacman -S python python-pip
```

---

## 📦 Instalar Dependências

O script utiliza a biblioteca **psutil** para coletar informações do sistema.

### Passo 1: Abrir Terminal (se ainda não estiver aberto)

```bash
# Já deve estar no terminal
```

### Passo 2: Instalar psutil

Execute um dos comandos abaixo:

#### Opção A: Instalação padrão (recomendado)
```bash
pip3 install psutil
```

#### Opção B: Instalação para usuário (se opção A não funcionar)
```bash
pip3 install --user psutil
```

#### Opção C: Com sudo (se outras opções falharem)
```bash
sudo pip3 install psutil
```

**Saída esperada:**
```
Collecting psutil
  Downloading psutil-5.9.5-cp39-cp39-linux_x86_64.whl (268 kB)
Installing collected packages: psutil
Successfully installed psutil-5.9.5
```

### Passo 3: Verificar se foi instalado corretamente

```bash
python3 -c "import psutil; print('psutil instalado com sucesso!')"
```

Se aparecer `psutil instalado com sucesso!`, tudo está pronto! ✅

---

## 🚀 Executar o Script

### Preparação

Primeiro, você precisa saber onde está o arquivo `relatorio_desempenho.py`. Normalmente está em:
- `/home/jonathan/Documentos/relatorio_desempenho.py`

### Passo 1: Navegar até a pasta do script

```bash
cd /home/jonathan/Documentos
```

Você pode verificar se o arquivo está lá com:

```bash
ls -la relatorio_desempenho.py
```

Deve aparecer algo como:
```
-rw-r--r-- 1 jonathan jonathan 18234 May 27 10:30 relatorio_desempenho.py
```

### Passo 2: Executar o script (Uso Básico)

Execute o comando abaixo:

```bash
python3 relatorio_desempenho.py
```

**Tempo de execução:** 5-15 segundos (depende do seu sistema)

**Saída esperada:**
```
🔍 Verificando Sistema Operacional...
📊 Coletando informações do sistema...
⚙️  Analisando CPU...
💾 Analisando Memória...
💿 Analisando Disco...
🌐 Coletando informações de Rede...
📈 Analisando Processos...
⚠️  Analisando Logs do Sistema...
🎨 Gerando Relatório em HTML...

✅ Relatório gerado com sucesso!
📁 Arquivo: relatorio_desempenho.html
📍 Caminho absoluto: /home/jonathan/Documentos/relatorio_desempenho.html
```

### Passo 3: Executar com arquivo de saída customizado

Se quiser salvar com nome diferente ou em local diferente:

```bash
python3 relatorio_desempenho.py /home/jonathan/Documentos/meu_relatorio.html
```

Ou com data no nome:

```bash
python3 relatorio_desempenho.py ~/relatorio_$(date +%Y%m%d_%H%M%S).html
```

### Passo 4: Executar com permissões elevadas (para análise completa de logs)

Para ler todos os logs do sistema (requer senha):

```bash
sudo python3 relatorio_desempenho.py
```

Será pedida sua senha de usuário. Digite-a e pressione **Enter**.

---

## 👁️ Visualizar o Relatório

### Opção 1: Abrir no navegador padrão

```bash
firefox relatorio_desempenho.html
```

Ou com outro navegador:

```bash
chromium relatorio_desempenho.html
```

```bash
google-chrome relatorio_desempenho.html
```

### Opção 2: Abrir arquivo pelo gerenciador de arquivos

1. Abra o **Gerenciador de Arquivos**
2. Navegue até `/home/jonathan/Documentos`
3. Procure por `relatorio_desempenho.html`
4. Clique duas vezes para abrir

### Opção 3: Abrir arquivo específico

Se salvou com um nome diferente:

```bash
firefox /home/jonathan/Documentos/meu_relatorio.html
```

---

## 💡 Exemplos Práticos

### Exemplo 1: Gerar e abrir relatório em uma linha

```bash
python3 relatorio_desempenho.py && firefox relatorio_desempenho.html
```

### Exemplo 2: Gerar relatório com timestamp no nome

```bash
ARQUIVO="relatorio_$(date +%Y%m%d_%H%M%S).html"
python3 relatorio_desempenho.py "$ARQUIVO"
echo "Relatório salvo em: $ARQUIVO"
```

### Exemplo 3: Gerar relatório em pasta específica

```bash
mkdir -p ~/relatorios
python3 relatorio_desempenho.py ~/relatorios/relatorio_completo.html
```

### Exemplo 4: Executar múltiplas vezes

```bash
for i in {1..3}; do
    echo "Gerando relatório $i..."
    python3 relatorio_desempenho.py ~/relatorio_$i.html
    sleep 5
done
```

### Exemplo 5: Agendar execução diária (cron)

Abra o editor de crontab:

```bash
crontab -e
```

Adicione a linha abaixo para executar diariamente às 9h da manhã:

```bash
0 9 * * * /usr/bin/python3 /home/jonathan/Documentos/relatorio_desempenho.py /home/jonathan/Documentos/relatorios/relatorio_$(date +\%Y\%m\%d).html
```

---

## 🐛 Troubleshooting

### ❌ Problema: "Módulo psutil não encontrado"

**Mensagem de erro:**
```
ModuleNotFoundError: No module named 'psutil'
```

**Solução:**

1. Verifique se foi instalado:
```bash
pip3 list | grep psutil
```

2. Se não aparecer, instale:
```bash
pip3 install psutil
```

3. Se o problema persistir, use:
```bash
pip3 install --upgrade pip
pip3 install psutil
```

---

### ❌ Problema: "Permissão negada ao ler logs"

**Mensagem de erro:**
```
PermissionError: [Errno 13] Permission denied: '/var/log/syslog'
```

**Solução:**

Execute o script com sudo:

```bash
sudo python3 relatorio_desempenho.py
```

Isso permitirá ler todos os arquivos de log do sistema.

---

### ❌ Problema: "Python3 não encontrado"

**Mensagem de erro:**
```
python3: command not found
```

**Solução:**

Instale Python:

```bash
# Ubuntu/Debian
sudo apt install python3

# Fedora
sudo dnf install python3

# CentOS
sudo yum install python3
```

---

### ❌ Problema: "Arquivo HTML não foi criado"

**Possível causa:** Permissão de escrita na pasta

**Solução:**

1. Verifique permissões:
```bash
ls -la /home/jonathan/Documentos
```

2. Se necessário, execute com permissão:
```bash
sudo python3 relatorio_desempenho.py
```

3. Ou crie uma pasta com permissão:
```bash
mkdir -p ~/meus_relatorios
chmod 755 ~/meus_relatorios
python3 relatorio_desempenho.py ~/meus_relatorios/relatorio.html
```

---

### ❌ Problema: "O script executa mas não mostra tudo"

**Possível causa:** Arquivo de log ausente ou permissão negada

**Solução:**

Este é normal! O script continua funcionando mesmo sem permissão para ler todos os logs. Execute com `sudo` para resultados completos:

```bash
sudo python3 relatorio_desempenho.py
```

---

### ❌ Problema: "Relatório HTML não abre no navegador"

**Solução:**

1. Verifique se o arquivo existe:
```bash
ls -la relatorio_desempenho.html
```

2. Abra manualmente no navegador:
```bash
firefox relatorio_desempenho.html
```

3. Se ainda não abrir, copie o caminho completo do arquivo e cole na barra de endereço do navegador.

---

## ✅ Verificação Final

Você está pronto quando:

- ✅ Python 3.6+ está instalado (`python3 --version` funciona)
- ✅ psutil está instalado (`python3 -c "import psutil"` não dá erro)
- ✅ Arquivo `relatorio_desempenho.py` existe
- ✅ Pode executar: `python3 relatorio_desempenho.py`
- ✅ Arquivo HTML foi criado: `relatorio_desempenho.html`
- ✅ Relatório abre no navegador

---

## 📊 O que o Relatório Mostra

Depois de executar o script, o relatório HTML contém:

### 1️⃣ Informações do Sistema
- Sistema Operacional
- Versão do Kernel
- Arquitetura
- Hostname
- Uptime
- Usuário

### 2️⃣ Processador (CPU)
- Uso atual em %
- Cores físicos
- Threads lógicas
- Frequência
- Média de carga (1, 5, 15 min)

### 3️⃣ Memória
- Uso de RAM com gráfico
- Total e disponível
- SWAP utilizado

### 4️⃣ Armazenamento
- Todas as partições
- Espaço livre/usado
- Percentual de uso
- Alertas visuais

### 5️⃣ Rede
- Bytes enviados/recebidos
- Pacotes processados
- Erros e descartes

### 6️⃣ Processos
- Top 10 por CPU
- Top 10 por memória
- PID e nomes

### 7️⃣ Logs do Sistema
- Erros detectados
- Avisos
- Últimas linhas de erro

---

## 📞 Dicas Importantes

1. **Execute com sudo se quiser dados completos**
   ```bash
   sudo python3 relatorio_desempenho.py
   ```

2. **Use nomes descritivos para o arquivo**
   ```bash
   python3 relatorio_desempenho.py relatorio_27_maio.html
   ```

3. **Crie uma pasta para armazenar históricos**
   ```bash
   mkdir -p ~/relatorios_sistema
   python3 relatorio_desempenho.py ~/relatorios_sistema/relatorio_$(date +%Y%m%d).html
   ```

4. **O relatório é compatível com email**
   - Pode ser enviado por email
   - Abre em qualquer navegador
   - Funciona offline

5. **Salve regularmente para comparar**
   - Gere relatórios diariamente
   - Compare o desempenho ao longo do tempo
   - Identifique padrões de problemas

---

## 🎓 Resumo Rápido

### Para Iniciantes

```bash
# 1. Abra o terminal

# 2. Instale psutil
pip3 install psutil

# 3. Acesse a pasta
cd /home/jonathan/Documentos

# 4. Execute o script
python3 relatorio_desempenho.py

# 5. Abra o relatório
firefox relatorio_desempenho.html
```

### Para Usuários Avançados

```bash
sudo python3 relatorio_desempenho.py ~/relatorios/relatorio_$(date +%Y%m%d_%H%M%S).html && firefox ~/relatorios/relatorio_*.html
```

---

## 📄 Arquivos Envolvidos

- **`relatorio_desempenho.py`** - Script principal (18 KB)
- **`relatorio_desempenho.html`** - Relatório gerado (200-400 KB)
- **`README_RELATORIO.md`** - Documentação adicional

---

## ✨ Conclusão

Você agora tem tudo para:

1. ✅ Instalar as dependências necessárias
2. ✅ Executar o script de análise
3. ✅ Gerar relatórios detalhados do sistema
4. ✅ Visualizar métricas de desempenho
5. ✅ Identificar problemas automaticamente

**Divirta-se analisando seu sistema! 🎉**

---

**Suporte:** Se encontrar problemas, consulte a seção [Troubleshooting](#troubleshooting) acima.

**Última atualização:** 27 de maio de 2026
