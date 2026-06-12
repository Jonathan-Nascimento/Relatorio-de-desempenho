# 📊 Analisador de Desempenho Multiplataforma (Linux & Windows)

Este projeto consiste em uma ferramenta robusta de monitoramento e análise de saúde de servidores e estações de trabalho, compatível com sistemas **Linux** e **Windows**.

A ferramenta coleta métricas críticas do sistema e gera um **relatório visual em HTML** profissional, facilitando a identificação de gargalos e erros sem a necessidade de ferramentas complexas de monitoramento.

## ✨ Funcionalidades Principais

- **Monitoramento de Hardware:** Uso de CPU (por core), Memória RAM, SWAP e Armazenamento (partições/unidades).
- **Análise de Rede:** Tráfego de dados, pacotes enviados/recebidos e detecção de erros em interfaces.
- **Top Processos:** Identificação automática dos 10 processos que mais consomem recursos.
- **Análise de Logs Inteligente:**
  - **Linux:** Varredura em `/var/log/syslog` e logs de kernel em busca de falhas críticas.
  - **Windows:** Integração com o **Event Viewer** para extrair erros e avisos recentes.
- **Saída Visual:** Relatório HTML5 responsivo com gráficos de barras e indicadores de status coloridos (Verde, Amarelo, Vermelho).

## 🚀 Como Executar

### Pré-requisitos
- Python 3.6 ou superior instalado.
- Biblioteca `psutil` (`pip install psutil`).

### No Linux
```bash
cd Linux
chmod +x relatorio_desempenho_linux.sh
sudo ./relatorio_desempenho_linux.sh
```

### No Windows
Abra o PowerShell como Administrador:
```powershell
cd Windows
.\relatorio_desempenho_windows.ps1
```

## 📂 Estrutura do Projeto

- `/Linux`: Scripts Python e Shell específicos para distribuições baseadas em Unix.
- `/Windows`: Scripts Python, Batch e PowerShell adaptados para o ecossistema Microsoft.

## 📊 Métricas Analisadas

| Métrica | Descrição |
| :--- | :--- |
| **CPU** | Percentual de uso, frequência atual e média de carga. |
| **Memória** | RAM Total vs Disponível e uso de memória virtual. |
| **Disco** | Espaço livre e ocupado em todas as montagens detectadas. |
| **Rede** | Contagem de erros de entrada/saída e descartes de pacotes. |
| **Serviços** | (Windows) Status de serviços críticos e serviços parados. |

## 🛠️ Tecnologias Utilizadas

- **Python 3** (Núcleo de coleta)
- **Psutil** (Interface de sistema)
- **HTML5/CSS3** (Visualização dos dados)
- **PowerShell/Bash** (Scripts de automação)

---
*Desenvolvido para facilitar a administração de sistemas.*