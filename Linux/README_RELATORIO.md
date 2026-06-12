# 📊 Analisador de Desempenho do Sistema Linux

Script Python para análise completa de desempenho do sistema Linux com geração de relatório em HTML.

## ✨ Funcionalidades

✅ **Verificação do Sistema Operacional** - Valida se está rodando em Linux
✅ **Análise de CPU** - Uso, cores, threads, frequência e carga média
✅ **Análise de Memória** - RAM e SWAP, total, usado e disponível
✅ **Análise de Disco** - Todas as partições com espaço livre/usado
✅ **Análise de Rede** - Tráfego, pacotes, erros e descartes
✅ **Monitoramento de Processos** - Top 10 por CPU e memória
✅ **Análise de Logs** - Detecta automaticamente erros nos logs do sistema
✅ **Relatório em HTML** - Interface visual profissional e responsiva

## 📋 Requisitos

- Python 3.6+
- Linux (qualquer distribuição)
- Biblioteca: `psutil`
- Acesso de leitura a `/var/log/` (recomendado para análise de logs)

## 🚀 Instalação

### 1. Verificar Python
```bash
python3 --version
```

### 2. Instalar dependências
```bash
pip install psutil
# ou para root
sudo pip install psutil
```

## 💻 Uso

### Uso Básico
```bash
python3 relatorio_desempenho.py
```
Gera: `relatorio_desempenho.html` (no diretório atual)

### Especificar arquivo de saída
```bash
python3 relatorio_desempenho.py /caminho/para/relatorio.html
```

### Executar com permissões elevadas (para logs)
```bash
sudo python3 relatorio_desempenho.py
```

## 📂 Estrutura do Relatório

O HTML gerado contém:

1. **Informações do Sistema**
   - SO, Kernel, Arquitetura
   - Hostname, Uptime, Usuário

2. **Processador (CPU)**
   - Uso atual em tempo real
   - Cores físicos e threads
   - Frequência de clock
   - Médias de carga (1, 5 e 15 minutos)

3. **Memória**
   - Uso de RAM com gráfico visual
   - SWAP utilizado
   - Valores em formato legível

4. **Armazenamento**
   - Tabela com todas as partições
   - Espaço livre/usado
   - Percentual de uso com alertas

5. **Rede**
   - Bytes enviados/recebidos
   - Pacotes processados
   - Erros e descartes

6. **Processos**
   - Top 10 por CPU
   - Top 10 por Memória
   - PID e nome dos processos

7. **Logs do Sistema**
   - Análise automática de `/var/log/syslog`, `/var/log/messages`, etc.
   - Detección de erros e avisos
   - Últimos 5 erros encontrados

## 🎨 Recursos do Relatório HTML

- **Responsivo** - Funciona em desktop, tablet e mobile
- **Visual Moderno** - Gradientes, cores e animações
- **Gráficos de Barras** - Visualização de uso percentual
- **Código Colorido** - Indica status (OK, Aviso, Erro)
- **Tabelas Interativas** - Com hover effects
- **Exportável** - Pode ser salvo, compartilhado ou impresso

## 🔍 Exemplos de Uso

### Gerar e abrir relatório
```bash
python3 relatorio_desempenho.py && firefox relatorio_desempenho.html
```

### Salvar em pasta específica
```bash
python3 relatorio_desempenho.py ~/Documentos/relatorio_$(date +%Y%m%d).html
```

### Gerar relatório periódico (cron)
```bash
# Adicionar ao crontab para executar diariamente às 9h
0 9 * * * /usr/bin/python3 /home/usuario/relatorio_desempenho.py /home/usuario/relatorios/relatorio_$(date +\%Y\%m\%d).html
```

### Monitorar com loop
```bash
while true; do
    python3 relatorio_desempenho.py relatorio_latest.html
    sleep 300  # A cada 5 minutos
done
```

## ⚙️ Personalização

Você pode modificar o script para:

- Alterar cores do relatório (procure por `#667eea`, `#764ba2`)
- Adicionar mais arquivos de log para análise
- Incluir análise de serviços específicos
- Exportar dados em JSON

## 🐛 Troubleshooting

### "Módulo psutil não encontrado"
```bash
pip install --user psutil
```

### "Permissão negada ao ler logs"
```bash
sudo python3 relatorio_desempenho.py
```

### Arquivo não salva
Verificar permissões no diretório:
```bash
ls -la /home/usuario/Documentos/
```

## 📊 Interpretando o Relatório

| Indicador | Verde (OK) | Amarelo (Aviso) | Vermelho (Erro) |
|-----------|-----------|-----------------|-----------------|
| CPU | < 80% | 80-95% | > 95% |
| RAM | < 80% | 80-95% | > 95% |
| Disco | < 80% | 80-95% | > 95% |
| Erros de Rede | 0 | 1-5 | > 5 |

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
⚠️  Analisando Logs do Sistema...
🎨 Gerando Relatório em HTML...

✅ Relatório gerado com sucesso!
📁 Arquivo: relatorio_desempenho.html
```

## 🔐 Segurança

- Script não requer internet
- Não coleta dados de rede externa
- Apenas lê informações locais
- Logs são analisados apenas localmente
- Arquivo HTML é gerado localmente

## 📄 Licença

Livre para uso pessoal e comercial.

## 🤝 Suporte

Dúvidas ou sugestões? O script inclui comentários detalhados no código.

---

**Criado em:** 27/05/2026
**Compatibilidade:** Linux (qualquer distribuição)
**Python:** 3.6+
