<div align="center">

```
   █████╗  ██████╗ ███████╗██████╗     ████████╗███████╗ ██████╗██╗  ██╗
  ██╔══██╗██╔═══██╗██╔════╝██╔══██╗    ╚══██╔══╝██╔════╝██╔════╝██║  ██║
  ███████║██║   ██║█████╗  ██████╔╝       ██║   █████╗  ██║     ███████║
  ██╔══██║██║   ██║██╔══╝  ██╔══██╗       ██║   ██╔══╝  ██║     ██╔══██║
  ██║  ██║╚██████╔╝██║     ██║  ██║       ██║   ███████╗╚██████╗██║  ██║
  ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝  ╚═╝       ╚═╝   ╚══════╝ ╚═════╝╚═╝  ╚═╝
```

**Atitude · Orientação · Força · Resultado**

*Alfredo Ociola Francisco Romano — Angola 2025*

---

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=flat-square&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Version](https://img.shields.io/badge/Version-2.0-orange?style=flat-square)
![Use](https://img.shields.io/badge/Use-Ethical%20%26%20Professional%20Only-red?style=flat-square)

</div>

---

## Índice

- [Sobre o Projecto](#sobre-o-projecto)
- [Pré-requisitos](#pré-requisitos)
- [Instalação e Execução](#instalação-e-execução)
- [Áreas do Toolkit](#áreas-do-toolkit)
- [Compatibilidade Cross-Platform](#compatibilidade-cross-platform)
- [Estrutura do Projecto](#estrutura-do-projecto)
- [Ferramentas Referenciadas](#ferramentas-referenciadas)
- [Aviso Legal](#aviso-legal)
- [Autor](#autor)

---

## Sobre o Projecto

O **AOFR Tech CyberKit** é um toolkit de cibersegurança interactivo desenvolvido em Python puro, desenhado para profissionais de segurança angolanos e da CPLP. Reúne num único script de linha de comandos os fluxos de trabalho mais comuns nas 7 especialidades da área, com cenários reais contextualizados para o mercado angolano.

**Versão 2.0** — universal, compatível com Windows (CMD/PowerShell), Linux e macOS, sem dependências externas de terceiros.

### O que o toolkit faz

- Guia o profissional passo a passo por procedimentos de cada especialidade
- Executa comandos reais no sistema (onde aplicável e seguro) ou exibe-os em modo **DRY-RUN** para comandos destrutivos ou que requerem autorização
- Adapta automaticamente todos os comandos ao sistema operativo detectado
- Inclui cenários reais baseados no contexto angolano (bancos, fintechs, telecomunicações)

---

## Pré-requisitos

| Requisito | Versão mínima | Notas |
|-----------|--------------|-------|
| Python    | 3.7+         | Incluso por defeito em Linux/macOS; [download](https://python.org) para Windows |
| Terminal  | Qualquer     | Windows 10+ CMD, PowerShell 5+, bash, zsh |
| Privilégios | Recomendado Admin/root | Necessário para alguns comandos de IR e Forense |

O script **não tem dependências pip externas** — usa apenas a biblioteca padrão do Python.

---

## Instalação e Execução

### Clonar o repositório

```bash
git clone https://github.com/aofr-tech/cyberkit.git
cd cyberkit
```

### Linux / macOS

```bash
python3 aofr_tech_cyberkit.py
```

Para executar directamente uma área específica:

```bash
python3 aofr_tech_cyberkit.py 1   # Analista de Segurança
python3 aofr_tech_cyberkit.py 6   # Pen Tester
```

### Windows (CMD)

```cmd
python aofr_tech_cyberkit.py
```

### Windows (PowerShell)

```powershell
python .\aofr_tech_cyberkit.py
```

> **Nota Windows:** Execute o terminal como **Administrador** para que os comandos de firewall, registo e IR funcionem correctamente. O script activa automaticamente o suporte a cores ANSI no Windows 10+.

---

## Áreas do Toolkit

### `[01]` Analista de Segurança — Blue Team
Wazuh SIEM, Elastic ELK Stack, análise de logs em tempo real, Threat Intelligence (VirusTotal, AbuseIPDB), correlação de eventos e OpenVAS. Cenário real: resposta a login suspeito num banco angolano.

### `[02]` Engenheiro de Segurança
Configuração profissional de firewall (iptables / Windows Defender Firewall), hardening CIS Benchmarks, WireGuard VPN, pipeline DevSecOps com Semgrep, Safety e Trivy. Cenário real: implementação Zero Trust.

### `[03]` Resposta a Incidentes (IR)
Colecta de artefactos voláteis (processos, conexões, utilizadores, ficheiros abertos), contenção e isolamento de rede, análise de causa raiz, timeline forense. Cenário real: ataque Ransomware LockBit em empresa de Luanda.

### `[04]` Forense Digital
Aquisição forense de disco (dd, dcfldd, FTK Imager, E01), Volatility 3 para análise de memória RAM, The Sleuth Kit, forense móvel com ADB, análise SQLite. Cenário real: fraude bancária BIC — cadeia de custódia para tribunal.

### `[05]` Analista de Malware
Análise estática (hashes, strings, UPX, VirusTotal API), análise dinâmica com Cuckoo Sandbox, captura de tráfego, criação de regras YARA e Sigma. Cenário real: identificação de LockBit e distribuição de IOCs via MISP.

### `[06]` Testador de Penetração (Ethical Hacking)
OSINT com theHarvester e amass, enumeração com Nmap/Gobuster/ffuf, web pentesting OWASP Top 10 (SQLi, XSS, IDOR, JWT), Active Directory (Kerberoasting, BloodHound, Responder). Cenário real: pen test API FinTech angolana.

### `[07]` Operador de Red Team
Sliver C2 Framework, post-exploitation e movimento lateral (impacket, CrackMapExec, BloodHound), campanhas de phishing com GoPhish + EvilGinx2, evasão EDR (LOLBins, AMSI Bypass, Process Injection). Cenário real: operação Red Team 8 semanas num banco angolano.

### `[08]` Referência Rápida
Tabela de comandos essenciais por categoria: Rede & Scan, Passwords, Exploração, Forense, Active Directory, e (no Windows) comandos PowerShell específicos.

---

## Compatibilidade Cross-Platform

| Funcionalidade | Windows 10+ | Linux | macOS |
|----------------|:-----------:|:-----:|:-----:|
| Menu interactivo | ✅ | ✅ | ✅ |
| Cores ANSI | ✅ (auto) | ✅ | ✅ |
| UTF-8 / Banner | ✅ (chcp 65001) | ✅ | ✅ |
| Colecta IR artefactos | ✅ (tasklist, sc) | ✅ | ✅ |
| Firewall rules | ✅ (netsh) | ✅ (iptables) | ✅ |
| Hash de ficheiros | ✅ (certutil) | ✅ (sha256sum) | ✅ |
| Logs do sistema | ✅ (Get-EventLog) | ✅ (journalctl) | ✅ |
| Paths temporários | ✅ (%TEMP%) | ✅ (/tmp) | ✅ |
| Processos | ✅ (tasklist) | ✅ (ps) | ✅ |
| Conexões de rede | ✅ (netstat -ano) | ✅ (ss/netstat) | ✅ |

### Ferramentas opcionais recomendadas no Windows

Para máxima cobertura de funcionalidades, instale via [Chocolatey](https://chocolatey.org/):

```powershell
# Instalar Chocolatey primeiro (PowerShell como Admin)
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Ferramentas do toolkit
choco install nmap wireshark python git curl 7zip -y
choco install yara hashcat -y
```

Ou via `winget`:

```powershell
winget install nmap.nmap WiresharkFoundation.Wireshark Python.Python.3 Git.Git
```

---

## Estrutura do Projecto

```
aofr-tech-cyberkit/
│
├── aofr_tech_cyberkit.py   # Script principal — único ficheiro necessário
└── README.md               # Este ficheiro
```

O toolkit foi deliberadamente concebido como **ficheiro único** para facilidade de distribuição, transferência via USB ou execução imediata em sistemas sem gestor de pacotes.

---

## Ferramentas Referenciadas

O toolkit referencia e integra (quando disponíveis no sistema) as seguintes ferramentas da indústria:

**Blue Team / SIEM:** Wazuh, Elastic Stack, Filebeat, OpenVAS, GVM

**Forense:** Volatility 3, The Sleuth Kit, Autopsy, FTK Imager, dd, dcfldd, LiME, foremost, scalpel, ADB, exiftool, sqlite3

**Pen Testing:** Nmap, Gobuster, ffuf, SQLmap, theHarvester, amass, Metasploit, Burp Suite

**Red Team:** Sliver C2, BloodHound, impacket (suite completa), CrackMapExec, Responder, Hashcat, John the Ripper, Hydra, GoPhish, EvilGinx2

**DevSecOps:** Semgrep, Safety, Trivy, detect-secrets, Docker

**YARA / Threat Intel:** YARA, Sigma, MISP, VirusTotal API, AbuseIPDB API, ANY.RUN API

---

## Aviso Legal

> ⚠️ **IMPORTANTE — LEIA ANTES DE USAR**

Este toolkit destina-se **exclusivamente** a uso profissional e ético, nas seguintes condições:

- Profissionais de cibersegurança certificados ou em formação
- Ambientes de laboratório, CTF e sandboxes controladas
- Operações de pen testing e red team **com autorização escrita prévia** do proprietário dos sistemas
- Investigações forenses conduzidas por autoridades competentes ou peritos legalmente constituídos
- Programas de Bug Bounty com âmbito definido

**É estritamente proibido** utilizar este toolkit ou qualquer técnica aqui demonstrada em sistemas, redes ou dados sem autorização explícita. O autor não se responsabiliza por qualquer uso indevido.

Em Angola, a utilização não autorizada de sistemas informáticos é regulada pela **Lei n.º 7/17 — Lei sobre os Crimes Informáticos** e pelo **Decreto Presidencial n.º 202/11** sobre Protecção de Dados Pessoais.

---

## Autor

**Alfredo Ociola Francisco Romano**
AOFR TECH · Angola · 2025

> *"A segurança não é um produto, é um processo."*

---

<div align="center">

**AOFR TECH — Atitude · Orientação · Força · Resultado**

*Feito com 🇦🇴 em Angola*

</div>
