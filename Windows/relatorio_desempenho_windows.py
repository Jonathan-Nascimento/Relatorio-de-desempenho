#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Análise de Desempenho do Sistema Windows
Gera relatório em HTML com métricas de desempenho e análise de logs
"""

import os
import sys
import psutil
import subprocess
import platform
from datetime import datetime
from pathlib import Path
import json
import ctypes

class AnalisadorSistemaWindows:
    def __init__(self):
        self.timestamp = datetime.now()
        self.dados = {}
        self.erros = []
        
    def verificar_so(self):
        """Verifica se está rodando em Windows"""
        if platform.system() != "Windows":
            raise Exception(f"Este script é compatível apenas com Windows. SO detectado: {platform.system()}")
        return True
    
    def coletar_cpu(self):
        """Coleta informações de CPU"""
        self.dados['cpu'] = {
            'percentual_uso': psutil.cpu_percent(interval=1),
            'cores': psutil.cpu_count(logical=False),
            'threads': psutil.cpu_count(logical=True),
            'frequencia': psutil.cpu_freq().current if psutil.cpu_freq() else "N/A",
            'media_carga': psutil.cpu_percent(interval=0.1, percpu=True)
        }
    
    def coletar_memoria(self):
        """Coleta informações de memória"""
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        self.dados['memoria'] = {
            'total': self._formatar_bytes(mem.total),
            'usado': self._formatar_bytes(mem.used),
            'disponivel': self._formatar_bytes(mem.available),
            'percentual': mem.percent,
            'swap_total': self._formatar_bytes(swap.total),
            'swap_usado': self._formatar_bytes(swap.used),
            'swap_percentual': swap.percent
        }
    
    def coletar_disco(self):
        """Coleta informações de disco"""
        self.dados['disco'] = {}
        for particao in psutil.disk_partitions():
            try:
                uso = psutil.disk_usage(particao.mountpoint)
                self.dados['disco'][particao.mountpoint] = {
                    'dispositivo': particao.device,
                    'tipo': particao.fstype,
                    'total': self._formatar_bytes(uso.total),
                    'usado': self._formatar_bytes(uso.used),
                    'livre': self._formatar_bytes(uso.free),
                    'percentual': uso.percent
                }
            except PermissionError:
                pass
    
    def coletar_rede(self):
        """Coleta informações de rede"""
        net = psutil.net_io_counters()
        interfaces = psutil.net_if_stats()
        
        self.dados['rede'] = {
            'bytes_enviados': self._formatar_bytes(net.bytes_sent),
            'bytes_recebidos': self._formatar_bytes(net.bytes_recv),
            'pacotes_enviados': net.packets_sent,
            'pacotes_recebidos': net.packets_recv,
            'erros': net.errin + net.errout,
            'descartes': net.dropin + net.dropout,
            'interfaces': len(interfaces),
            'interfaces_ativas': sum(1 for intf in interfaces.values() if intf.isup)
        }
    
    def coletar_processos(self):
        """Coleta top 10 processos por uso de CPU e memória"""
        processos_cpu = []
        processos_mem = []
        
        try:
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    pinfo = proc.info
                    processos_cpu.append(pinfo)
                    processos_mem.append(pinfo)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
        except:
            pass
        
        processos_cpu.sort(key=lambda x: x['cpu_percent'], reverse=True)
        processos_mem.sort(key=lambda x: x['memory_percent'], reverse=True)
        
        self.dados['processos'] = {
            'top_cpu': processos_cpu[:10],
            'top_memoria': processos_mem[:10]
        }
    
    def obter_eventos_windows(self):
        """Tenta coletar eventos de erro do Event Viewer do Windows"""
        self.dados['eventos'] = {}
        
        try:
            # Tentar usar PowerShell para acessar Event Viewer
            comando_ps = """
            Get-EventLog -LogName System -Newest 50 | 
            Where-Object {$_.EntryType -eq 'Error' -or $_.EntryType -eq 'Warning'} |
            Select-Object TimeGenerated, EntryType, Source, Message |
            ConvertTo-Json
            """
            
            resultado = subprocess.run(
                ['powershell', '-Command', comando_ps],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if resultado.returncode == 0 and resultado.stdout:
                eventos = json.loads(resultado.stdout)
                if not isinstance(eventos, list):
                    eventos = [eventos]
                
                self.dados['eventos']['sistema'] = {
                    'total_eventos': len(eventos),
                    'ultimos_eventos': eventos[:5]
                }
        except Exception as e:
            self.dados['eventos']['sistema'] = {'erro': f'Não foi possível ler Event Viewer: {str(e)[:100]}'}
    
    def coletar_servicos_windows(self):
        """Coleta informações de serviços do Windows"""
        self.dados['servicos'] = {}
        
        try:
            resultado = subprocess.run(
                ['powershell', '-Command', 'Get-Service | Where-Object {$_.Status -eq "Stopped"} | Select-Object Name, Status | ConvertTo-Json'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if resultado.returncode == 0:
                servicos = json.loads(resultado.stdout)
                if not isinstance(servicos, list):
                    servicos = [servicos]
                
                self.dados['servicos']['parados'] = len(servicos)
                self.dados['servicos']['lista'] = servicos[:10]
        except:
            self.dados['servicos']['parados'] = 'N/A'
    
    def obter_info_sistema(self):
        """Obtém informações gerais do sistema"""
        try:
            # Obter versão do Windows mais precisamente
            versao_completa = platform.win32_ver()
            
            self.dados['sistema'] = {
                'so': platform.system(),
                'versao': versao_completa[1] if versao_completa[1] else platform.release(),
                'build': versao_completa[2] if versao_completa[2] else "N/A",
                'arquitetura': platform.machine(),
                'hostname': platform.node(),
                'uptime': self._obter_uptime_windows(),
                'usuario': os.getenv('USERNAME', 'desconhecido'),
                'computador': os.getenv('COMPUTERNAME', os.getenv('HOSTNAME', 'desconhecido')),
                'timestamp': self.timestamp.isoformat()
            }
        except:
            self.dados['sistema'] = {
                'so': platform.system(),
                'versao': platform.release(),
                'arquitetura': platform.machine(),
                'hostname': platform.node(),
                'usuario': os.getenv('USERNAME', 'desconhecido'),
                'timestamp': self.timestamp.isoformat()
            }
    
    def _obter_uptime_windows(self):
        """Calcula tempo desde o último boot no Windows"""
        try:
            # Usar WMI para obter tempo de boot
            resultado = subprocess.run(
                ['powershell', '-Command', '(Get-Date) - (Get-CimInstance Win32_OperatingSystem).LastBootUpTime'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if resultado.returncode == 0:
                uptime_str = resultado.stdout.strip()
                return uptime_str
            
            # Fallback: usar psutil
            boot_time = datetime.fromtimestamp(psutil.boot_time())
            diff = datetime.now() - boot_time
            
            dias = diff.days
            horas = diff.seconds // 3600
            minutos = (diff.seconds % 3600) // 60
            
            return f"{dias} dias, {horas} horas e {minutos} minutos"
        except:
            return "N/A"
    
    def _formatar_bytes(self, bytes_value):
        """Formata bytes para formato legível"""
        for unidade in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unidade}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"
    
    def gerar_html(self, arquivo_saida="relatorio_windows.html"):
        """Gera relatório em HTML"""
        html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Desempenho do Windows</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0078d4 0%, #107c10 100%);
            padding: 20px;
            color: #333;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        header {{
            background: linear-gradient(135deg, #0078d4 0%, #107c10 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        main {{
            padding: 30px;
        }}
        
        section {{
            margin-bottom: 40px;
            border-bottom: 2px solid #eee;
            padding-bottom: 30px;
        }}
        
        section:last-child {{
            border-bottom: none;
        }}
        
        h2 {{
            color: #0078d4;
            margin-bottom: 20px;
            font-size: 1.8em;
            border-left: 5px solid #0078d4;
            padding-left: 15px;
        }}
        
        .info-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }}
        
        .info-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #0078d4;
            transition: transform 0.3s;
        }}
        
        .info-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .info-card h3 {{
            color: #0078d4;
            margin-bottom: 10px;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .info-card p {{
            font-size: 1.5em;
            font-weight: bold;
            color: #333;
        }}
        
        .barra-progresso {{
            width: 100%;
            height: 8px;
            background: #ddd;
            border-radius: 4px;
            margin-top: 10px;
            overflow: hidden;
        }}
        
        .barra-progresso-preenchida {{
            height: 100%;
            background: linear-gradient(90deg, #0078d4, #107c10);
            border-radius: 4px;
            transition: width 0.3s;
        }}
        
        .alerta {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 4px;
        }}
        
        .critico {{
            background: #f8d7da;
            border-left: 4px solid #dc3545;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }}
        
        table th {{
            background: #0078d4;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
        }}
        
        table td {{
            padding: 12px;
            border-bottom: 1px solid #ddd;
        }}
        
        table tr:hover {{
            background: #f8f9fa;
        }}
        
        .status-ok {{
            color: #28a745;
            font-weight: bold;
        }}
        
        .status-aviso {{
            color: #ffc107;
            font-weight: bold;
        }}
        
        .status-erro {{
            color: #dc3545;
            font-weight: bold;
        }}
        
        footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #ddd;
        }}
        
        .resumo {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }}
        
        .logo-windows {{
            display: inline-block;
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #0078d4, #107c10);
            border-radius: 4px;
            margin-right: 10px;
            vertical-align: middle;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🪟 Relatório de Desempenho do Sistema Windows</h1>
            <p>Análise Completa do Windows - {self.timestamp.strftime('%d/%m/%Y às %H:%M:%S')}</p>
        </header>
        
        <main>
            <!-- Informações do Sistema -->
            <section>
                <h2>🖥️ Informações do Sistema</h2>
                <div class="info-grid">
                    <div class="info-card">
                        <h3>Sistema Operacional</h3>
                        <p>{self.dados['sistema'].get('so', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Versão</h3>
                        <p>{self.dados['sistema'].get('versao', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Build</h3>
                        <p>{self.dados['sistema'].get('build', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Arquitetura</h3>
                        <p>{self.dados['sistema'].get('arquitetura', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Computador</h3>
                        <p>{self.dados['sistema'].get('computador', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Usuário</h3>
                        <p>{self.dados['sistema'].get('usuario', 'N/A')}</p>
                    </div>
                    <div class="info-card">
                        <h3>Uptime</h3>
                        <p>{self.dados['sistema'].get('uptime', 'N/A')}</p>
                    </div>
                </div>
            </section>
            
            <!-- CPU -->
            <section>
                <h2>⚙️ Processador (CPU)</h2>
                <div class="info-grid">
                    <div class="info-card">
                        <h3>Uso de CPU</h3>
                        <p>{self.dados['cpu']['percentual_uso']:.1f}%</p>
                        <div class="barra-progresso">
                            <div class="barra-progresso-preenchida" style="width: {self.dados['cpu']['percentual_uso']}%"></div>
                        </div>
                    </div>
                    <div class="info-card">
                        <h3>Cores Físicos</h3>
                        <p>{self.dados['cpu']['cores']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Threads Lógicas</h3>
                        <p>{self.dados['cpu']['threads']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Frequência</h3>
                        <p>{self.dados['cpu']['frequencia']:.2f} MHz</p>
                    </div>
                </div>
            </section>
            
            <!-- Memória -->
            <section>
                <h2>💾 Memória</h2>
                <div class="info-grid">
                    <div class="info-card">
                        <h3>Uso de RAM</h3>
                        <p>{self.dados['memoria']['percentual']:.1f}%</p>
                        <div class="barra-progresso">
                            <div class="barra-progresso-preenchida" style="width: {self.dados['memoria']['percentual']}%"></div>
                        </div>
                    </div>
                    <div class="info-card">
                        <h3>RAM Total</h3>
                        <p>{self.dados['memoria']['total']}</p>
                    </div>
                    <div class="info-card">
                        <h3>RAM Usada</h3>
                        <p>{self.dados['memoria']['usado']}</p>
                    </div>
                    <div class="info-card">
                        <h3>RAM Disponível</h3>
                        <p>{self.dados['memoria']['disponivel']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Página (SWAP)</h3>
                        <p>{self.dados['memoria']['swap_percentual']:.1f}%</p>
                    </div>
                </div>
            </section>
            
            <!-- Disco -->
            <section>
                <h2>💿 Armazenamento</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Unidade</th>
                            <th>Tipo</th>
                            <th>Total</th>
                            <th>Usado</th>
                            <th>Livre</th>
                            <th>Uso %</th>
                        </tr>
                    </thead>
                    <tbody>
"""
        
        # Adicionar dados de disco
        for mountpoint, disco_info in self.dados['disco'].items():
            classe_status = 'status-ok' if disco_info['percentual'] < 80 else ('status-aviso' if disco_info['percentual'] < 95 else 'status-erro')
            html += f"""
                        <tr>
                            <td><strong>{mountpoint}</strong></td>
                            <td>{disco_info['tipo']}</td>
                            <td>{disco_info['total']}</td>
                            <td>{disco_info['usado']}</td>
                            <td>{disco_info['livre']}</td>
                            <td><span class="{classe_status}">{disco_info['percentual']:.1f}%</span></td>
                        </tr>
"""
        
        html += f"""
                    </tbody>
                </table>
            </section>
            
            <!-- Rede -->
            <section>
                <h2>🌐 Rede</h2>
                <div class="info-grid">
                    <div class="info-card">
                        <h3>Bytes Enviados</h3>
                        <p>{self.dados['rede']['bytes_enviados']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Bytes Recebidos</h3>
                        <p>{self.dados['rede']['bytes_recebidos']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Pacotes Enviados</h3>
                        <p>{self.dados['rede']['pacotes_enviados']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Pacotes Recebidos</h3>
                        <p>{self.dados['rede']['pacotes_recebidos']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Interfaces Ativas</h3>
                        <p>{self.dados['rede']['interfaces_ativas']}/{self.dados['rede']['interfaces']}</p>
                    </div>
                    <div class="info-card">
                        <h3>Erros/Descartes</h3>
                        <p class="status-{'erro' if self.dados['rede']['erros'] > 0 else 'ok'}">{self.dados['rede']['erros']} erros</p>
                    </div>
                </div>
            </section>
            
            <!-- Processos -->
            <section>
                <h2>📈 Top 10 Processos por CPU</h2>
                <table>
                    <thead>
                        <tr>
                            <th>PID</th>
                            <th>Nome do Processo</th>
                            <th>CPU %</th>
                            <th>Memória %</th>
                        </tr>
                    </thead>
                    <tbody>
"""
        
        for proc in self.dados['processos']['top_cpu']:
            html += f"""
                        <tr>
                            <td>{proc['pid']}</td>
                            <td>{proc['name']}</td>
                            <td>{proc['cpu_percent']:.2f}%</td>
                            <td>{proc['memory_percent']:.2f}%</td>
                        </tr>
"""
        
        html += """
                    </tbody>
                </table>
            </section>
            
            <section>
                <h2>💾 Top 10 Processos por Memória</h2>
                <table>
                    <thead>
                        <tr>
                            <th>PID</th>
                            <th>Nome do Processo</th>
                            <th>Memória %</th>
                            <th>CPU %</th>
                        </tr>
                    </thead>
                    <tbody>
"""
        
        for proc in self.dados['processos']['top_memoria']:
            html += f"""
                        <tr>
                            <td>{proc['pid']}</td>
                            <td>{proc['name']}</td>
                            <td>{proc['memory_percent']:.2f}%</td>
                            <td>{proc['cpu_percent']:.2f}%</td>
                        </tr>
"""
        
        html += """
                    </tbody>
                </table>
            </section>
"""
        
        # Seção de Eventos
        if self.dados.get('eventos'):
            html += """
            <section>
                <h2>⚠️ Eventos do Sistema (Event Viewer)</h2>
"""
            
            if 'sistema' in self.dados['eventos']:
                evento_info = self.dados['eventos']['sistema']
                if 'erro' in evento_info:
                    html += f'<div class="alerta">{evento_info["erro"]}</div>'
                else:
                    html += f"""
                <div class="alerta critico">
                    <strong>Eventos do Registro do Sistema</strong><br>
                    Total de erros/avisos: {evento_info.get('total_eventos', 0)}<br>
                    <strong>Últimos 5 eventos:</strong>
                    <ul>
"""
                    for evento in evento_info.get('ultimos_eventos', []):
                        html += f"<li>{str(evento)[:100]}...</li>"
                    html += "</ul></div>"
            
            html += "</section>"
        
        # Seção de Serviços
        if self.dados.get('servicos'):
            html += f"""
            <section>
                <h2>🔧 Serviços do Windows</h2>
                <div class="info-card">
                    <h3>Serviços Parados</h3>
                    <p>{self.dados['servicos'].get('parados', 'N/A')}</p>
                </div>
            </section>
"""
        
        html += f"""
        </main>
        
        <footer>
            <p>Relatório gerado em {self.timestamp.strftime('%d/%m/%Y às %H:%M:%S')}</p>
            <p>Sistema: {self.dados['sistema'].get('so', 'N/A')} {self.dados['sistema'].get('versao', 'N/A')}</p>
        </footer>
    </div>
</body>
</html>
"""
        
        # Salvar arquivo
        with open(arquivo_saida, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return arquivo_saida
    
    def executar(self, arquivo_saida="relatorio_windows.html"):
        """Executa todas as análises e gera relatório"""
        try:
            print("🔍 Verificando Sistema Operacional...")
            self.verificar_so()
            
            print("📊 Coletando informações do sistema...")
            self.obter_info_sistema()
            
            print("⚙️  Analisando CPU...")
            self.coletar_cpu()
            
            print("💾 Analisando Memória...")
            self.coletar_memoria()
            
            print("💿 Analisando Disco...")
            self.coletar_disco()
            
            print("🌐 Coletando informações de Rede...")
            self.coletar_rede()
            
            print("📈 Analisando Processos...")
            self.coletar_processos()
            
            print("⚠️  Lendo Eventos do Sistema...")
            self.obter_eventos_windows()
            
            print("🔧 Verificando Serviços...")
            self.coletar_servicos_windows()
            
            print("🎨 Gerando Relatório em HTML...")
            arquivo = self.gerar_html(arquivo_saida)
            
            print(f"\n✅ Relatório gerado com sucesso!")
            print(f"📁 Arquivo: {arquivo}")
            print(f"📍 Caminho: {os.path.abspath(arquivo)}")
            
            return arquivo
            
        except Exception as e:
            print(f"\n❌ Erro ao executar análise: {e}")
            raise

if __name__ == "__main__":
    try:
        # Definir arquivo de saída (pode ser customizado via argumento)
        arquivo_saida = sys.argv[1] if len(sys.argv) > 1 else "relatorio_windows.html"
        
        # Executar análise
        analisador = AnalisadorSistemaWindows()
        analisador.executar(arquivo_saida)
        
    except Exception as e:
        print(f"Erro fatal: {e}")
        sys.exit(1)
