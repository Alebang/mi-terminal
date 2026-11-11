#!/usr/bin/env python3
''''true
# --- UNIVERSAL BASH / PYTHON BOOTSTRAP ---
# Permite ejecutar: sudo bash setup_terminal_gcloud.py o ./setup_terminal_gcloud.py
if command -v python3 >/dev/null 2>&1; then
    exec python3 "$0" "$@"
elif command -v python >/dev/null 2>&1; then
    exec python "$0" "$@"
else
    echo "[*] Python 3 no detectado. Instalando..."
    if command -v apt-get >/dev/null 2>&1; then
        apt-get update -y && apt-get install -y python3
        exec python3 "$0" "$@"
    else
        echo "[!] Error: Se requiere python3 para este instalador."
        exit 1
    fi
fi
exit 0
'''
# -*- coding: utf-8 -*-
"""
================================================================================
          PABLOTEC // GCLOUD ORBITAL NODE SETUP (DEBIAN 13 TRIXIE)
================================================================================
 Script de aprovisionamiento automatizado y optimizado para Google Cloud Compute
 Engine (Headless / SSH). Disenado para instancias ligeras (e2-micro / e2-small)
 con arquitectura x86_64 sobre Debian 13 (Trixie).

 Caracteristicas clave:
   - 100% Nativo Linux / SSH (Cero sobrecarga de Windows).
   - Autodeteccion de RAM y creacion automatica de Swap de 2 GB en disco SSD
     para blindar el sistema contra bloqueos OOM (Out Of Memory).
   - Fastfetch y Bootloader tematico Cloud (VPC IP, Public IP, vCPU, RAM, Disco).
   - Prompt Starship en capsula continua optimizado para conexion remota SSH (cero lag).
   - Suite moderna en Rust/Go: eza, batcat, ripgrep, fd-find, fzf, zoxide.
   - Micro editor con atajos estandar y tema Cyberpunk propio.
   - Comandos de administracion remota: ports, myip, health, extract, weather.
================================================================================
"""

import os
import sys

# --- VERIFICACION DE PLATAFORMA ---
if sys.platform == "win32":
    print("\n[!] Este script está diseñado exclusivamente para servidores Linux (Google Cloud Debian 13).")
    print("    Para Windows o WSL, ejecuta setup_terminal_v3_1.py o setup_terminal_V3.py.\n")
    sys.exit(1)

import subprocess
import shutil
import urllib.request
import pwd
import json

# --- VERIFICACION DE PRIVILEGIOS DE ROOT ---
def ensure_root():
    if os.geteuid() != 0:
        print("[!] Este script requiere permisos de superusuario (root) para instalar paquetes y configurar el sistema.")
        print("    Por favor, ejecutalo con: sudo python3 setup_terminal_gcloud.py")
        sys.exit(1)

def get_target_user_info():
    """Obtiene el usuario real que invoco sudo para configurar su /home."""
    sudo_user = os.environ.get("SUDO_USER")
    if sudo_user:
        try:
            pw = pwd.getpwnam(sudo_user)
            return pw.pw_name, pw.pw_dir, pw.pw_uid, pw.pw_gid
        except KeyError:
            pass
    # Fallback a root si se ejecuto como root directo
    pw = pwd.getpwuid(os.getuid())
    return pw.pw_name, pw.pw_dir, pw.pw_uid, pw.pw_gid

def fix_ownership(path, uid, gid):
    """Aplica chown recursivo para que el usuario real sea dueno de sus archivos de config."""
    try:
        os.chown(path, uid, gid)
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                for d in dirs:
                    os.chown(os.path.join(root, d), uid, gid)
                for f in files:
                    os.chown(os.path.join(root, f), uid, gid)
    except Exception:
        pass

def snapshot_file(path):
    """Guarda una copia .pre_gcloud.bak del fichero preexistente (solo la primera vez)."""
    path = str(path)
    bak = path + ".pre_gcloud.bak"
    if os.path.exists(path) and not os.path.exists(bak):
        shutil.copy2(path, bak)


def restore_or_remove(path):
    """Restaura la version previa si existe copia; si no, elimina el fichero creado por el instalador."""
    path = str(path)
    bak = path + ".pre_gcloud.bak"
    if os.path.exists(bak):
        shutil.move(bak, path)
    elif os.path.exists(path):
        os.remove(path)

# --- 1. GESTION DE MEMORIA SWAP AUTOMATICA ---
def configure_swap():
    print("\n" + "="*70)
    print(" [1/6] ANALIZANDO MEMORIA Y CONFIGURANDO SWAP INTELIGENTE")
    print("="*70)
    
    # Leer memoria total en KB
    mem_total_kb = 0
    try:
        with open("/proc/meminfo", "r") as f:
            for line in f:
                if line.startswith("MemTotal:"):
                    mem_total_kb = int(line.split()[1])
                    break
    except Exception:
        pass

    mem_total_mb = mem_total_kb // 1024
    print(f"  -> Memoria RAM fisica detectada: {mem_total_mb} MB")

    # Comprobar si ya existe swap activo
    has_swap = False
    try:
        with open("/proc/swaps", "r") as f:
            lines = f.readlines()
            if len(lines) > 1:
                has_swap = True
    except Exception:
        pass

    if has_swap:
        print("  [OK] Ya existe memoria Swap activa en el sistema. Omitiendo creacion.")
        return

    # Si la maquina tiene <= 2.5 GB de RAM, crear swap de 2 GB
    if mem_total_mb <= 2560:
        print("  -> Instancia de recursos moderados (<= 2 GB). Creando Swapfile de 2 GB en disco SSD...", flush=True)
        swap_path = "/swapfile"
        try:
            # Intentar fallocate primero (rapido), fallback a dd
            res = subprocess.run(["fallocate", "-l", "2G", swap_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if res.returncode != 0:
                subprocess.run(["dd", "if=/dev/zero", f"of={swap_path}", "bs=1M", "count=2048", "status=progress"], check=True)
            
            os.chmod(swap_path, 0o600)
            subprocess.run(["mkswap", swap_path], check=True, stdout=subprocess.DEVNULL)
            subprocess.run(["swapon", swap_path], check=True)

            # Persistencia en /etc/fstab
            fstab_entry = f"{swap_path} none swap sw 0 0\n"
            with open("/etc/fstab", "r") as f:
                content = f.read()
            if swap_path not in content:
                with open("/etc/fstab", "a") as f:
                    f.write(fstab_entry)

            # Optimizar swappiness a 10 (solo usar swap cuando la RAM este al 90%)
            subprocess.run(["sysctl", "vm.swappiness=10"], check=False, stdout=subprocess.DEVNULL)
            sysctl_file = "/etc/sysctl.d/99-swappiness.conf"
            with open(sysctl_file, "w") as f:
                f.write("vm.swappiness=10\nvm.vfs_cache_pressure=50\n")

            print("  [OK] Archivo Swap de 2 GB creado y blindado con swappiness=10.")
        except Exception as e:
            print(f"  [!] Aviso: No se pudo configurar Swap automaticamente: {e}")
    else:
        print("  [OK] La maquina dispone de suficiente RAM fisica (>2.5 GB). No requiere Swap adicional.")

# --- 2. INSTALACION DE PAQUETES NATIVOS DEBIAN 13 ---
def install_system_packages():
    print("\n" + "="*70)
    print(" [2/6] ACTUALIZANDO REPOSITORIOS E INSTALANDO PAQUETES (DEBIAN 13)")
    print("="*70)
    
    os.environ["DEBIAN_FRONTEND"] = "noninteractive"
    subprocess.run(["apt-get", "update", "-y"], check=False)

    base_pkgs = [
        "curl", "wget", "git", "ca-certificates", "gnupg", "lsb-release",
        "fzf", "zoxide", "bat", "ripgrep", "fd-find", "micro",
        "jq", "unzip", "btop", "fontconfig", "build-essential", "7zip"
    ]
    print(f"  -> Instalando paquetes base: {', '.join(base_pkgs)}...", flush=True)
    subprocess.run(["apt-get", "install", "-y"] + base_pkgs, check=False)

    # Enlaces simbolicos nativos a nivel de sistema para fd y bat
    if shutil.which("fdfind") and not os.path.exists("/usr/local/bin/fd"):
        try:
            os.symlink(shutil.which("fdfind"), "/usr/local/bin/fd")
            print("  [OK] Enlace simbolico creado: /usr/local/bin/fd -> fdfind")
        except Exception:
            pass
    if shutil.which("batcat") and not os.path.exists("/usr/local/bin/bat"):
        try:
            os.symlink(shutil.which("batcat"), "/usr/local/bin/bat")
            print("  [OK] Enlace simbolico creado: /usr/local/bin/bat -> batcat")
        except Exception:
            pass

    # 1. Repositorio e instalacion de eza
    print("  -> Configurando repositorio oficial de eza...", flush=True)
    try:
        os.makedirs("/etc/apt/keyrings", exist_ok=True)
        keyring_path = "/etc/apt/keyrings/gierens.gpg"
        res_key = subprocess.run(
            "wget -qO- https://raw.githubusercontent.com/eza-community/eza/main/deb.asc | gpg --dearmor --yes -o /etc/apt/keyrings/gierens.gpg",
            shell=True, check=False
        )
        with open("/etc/apt/sources.list.d/gierens.list", "w") as f:
            f.write("deb [signed-by=/etc/apt/keyrings/gierens.gpg] http://deb.gierens.de stable main\n")
        subprocess.run(["apt-get", "update", "-y"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["apt-get", "install", "-y", "eza"], check=False)
        print("  [OK] eza instalado correctamente.")
    except Exception as e:
        print(f"  [!] Fallo instalando eza: {e}")

    # 2. Fastfetch (En Debian 13 Trixie esta en repos; si no, instalar .deb oficial)
    print("  -> Comprobando / Instalando Fastfetch...", flush=True)
    if shutil.which("fastfetch") is None:
        res = subprocess.run(["apt-get", "install", "-y", "fastfetch"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if shutil.which("fastfetch") is None:
            # Descarga de fallback
            dpkg_arch = subprocess.run(["dpkg", "--print-architecture"], capture_output=True, text=True).stdout.strip() or "amd64"
            ff_deb = f"https://github.com/fastfetch-cli/fastfetch/releases/latest/download/fastfetch-linux-{dpkg_arch}.deb"
            tmp_deb = "/tmp/fastfetch.deb"
            try:
                req = urllib.request.Request(ff_deb, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=30) as resp, open(tmp_deb, "wb") as out_f:
                    shutil.copyfileobj(resp, out_f)
                subprocess.run(["dpkg", "-i", tmp_deb], check=False, stdout=subprocess.DEVNULL)
                subprocess.run(["apt-get", "install", "-f", "-y"], check=False, stdout=subprocess.DEVNULL)
                if os.path.exists(tmp_deb):
                    os.remove(tmp_deb)
            except Exception:
                pass
    if shutil.which("fastfetch"):
        print("  [OK] Fastfetch disponible.")
    else:
        print("  [!] Aviso: No se pudo instalar Fastfetch directamente.")

    # 3. Starship Prompt
    print("  -> Instalando Starship Prompt...", flush=True)
    if shutil.which("starship") is None:
        try:
            subprocess.run("curl -sS https://starship.rs/install.sh | sh -s -- -y", shell=True, check=True)
            print("  [OK] Starship instalado correctamente.")
        except Exception as e:
            print(f"  [!] Error instalando Starship: {e}")
    else:
        print("  [OK] Starship ya estaba instalado.")

# --- 3. CONFIGURACION DE MICRO EDITOR (TEMA CYBERPUNK) ---
def configure_micro(target_home, uid, gid):
    print("\n" + "="*70)
    print(" [3/6] CONFIGURANDO EDITOR MICRO (TEMA CYBERPUNK NETRUNNER)")
    print("="*70)
    
    micro_dir = os.path.join(target_home, ".config", "micro")
    colors_dir = os.path.join(micro_dir, "colorschemes")
    os.makedirs(colors_dir, exist_ok=True)

    theme_content = """# Cyberpunk Netrunner Theme for Micro Editor
color-link default "#f8f8f2,#0d0a1a"
color-link comment "#6272a4"
color-link identifier "#00f0ff"
color-link constant "#ff007f"
color-link constant.string "#ffe600"
color-link statement "#a855f7"
color-link symbol "#00ff9f"
color-link preproc "#ff007f"
color-link type "#00f0ff"
color-link special "#00ff9f"
color-link underlined "#00f0ff"
color-link error "bold #ff0055"
color-link todo "bold #ffe600"
color-link statusline "#00f0ff,#1a102f"
color-link tabbar "#00f0ff,#1a102f"
color-link indent-char "#2a1b4e"
color-link line-number "#6272a4,#0d0a1a"
color-link current-line-number "bold #00f0ff,#1a102f"
color-link cursor-line "#1a102f"
color-link color-column "#1a102f"
color-link divider "#2a1b4e,#0d0a1a"
"""
    snapshot_file(os.path.join(colors_dir, "cyberpunk.micro"))
    snapshot_file(os.path.join(micro_dir, "settings.json"))
    with open(os.path.join(colors_dir, "cyberpunk.micro"), "w", encoding="utf-8") as f:
        f.write(theme_content)

    settings = {
        "colorscheme": "cyberpunk",
        "tabsize": 4,
        "tabstospaces": True,
        "mouse": True,
        "savecursor": True,
        "softwrap": True,
        "scrollbar": True,
        "cursorline": True
    }
    with open(os.path.join(micro_dir, "settings.json"), "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=4)

    fix_ownership(micro_dir, uid, gid)
    print("  [OK] Micro configurado con tema Cyberpunk y soporte de raton.")

# --- 4. CONFIGURACION DE FASTFETCH PARA SERVIDOR GCLOUD ---
def configure_fastfetch(target_home, uid, gid):
    print("\n" + "="*70)
    print(" [4/6] CONFIGURANDO FASTFETCH TELEMETRY (GOOGLE CLOUD COMPUTE)")
    print("="*70)
    
    ff_dir = os.path.join(target_home, ".config", "fastfetch")
    os.makedirs(ff_dir, exist_ok=True)

    ff_config = {
        "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
        "logo": {
            "type": "small",
            "padding": {"top": 1, "right": 2}
        },
        "display": {
            "separator": " ❯ ",
            "color": {
                "keys": "cyan",
                "title": "magenta"
            },
            "bar": {
                "char": {"elapsed": "■", "total": "□"},
                "width": 12
            }
        },
        "modules": [
            {"type": "title", "color": {"user": "bright_cyan", "at": "bright_magenta", "host": "bright_cyan"}},
            {"type": "separator", "string": "─"},
            {"type": "os", "key": "󰕈 OS", "keyColor": "bright_magenta"},
            {"type": "host", "key": "󰒋 Cloud Host", "keyColor": "bright_cyan"},
            {"type": "kernel", "key": "󰌽 Kernel", "keyColor": "magenta"},
            {"type": "uptime", "key": "󰅐 Uptime", "keyColor": "cyan"},
            {"type": "shell", "key": "󰞌 Shell", "keyColor": "cyan"},
            {"type": "cpu", "key": "󰻠 vCPU", "keyColor": "magenta"},
            {"type": "memory", "key": "󰍛 Memory", "keyColor": "bright_cyan"},
            {"type": "swap", "key": "󰓡 Swap", "keyColor": "magenta"},
            {"type": "disk", "key": "󰋊 Root Disk (/)", "keyColor": "bright_cyan"},
            {"type": "localip", "key": "󰩟 Internal VPC IP", "keyColor": "bright_magenta"},
            {"type": "break"},
            {"type": "colors", "symbol": "circle"}
        ]
    }
    snapshot_file(os.path.join(ff_dir, "config.jsonc"))
    with open(os.path.join(ff_dir, "config.jsonc"), "w", encoding="utf-8") as f:
        json.dump(ff_config, f, indent=4)
    fix_ownership(ff_dir, uid, gid)
    print("  [OK] Fastfetch configurado para nodo en la nube.")

# --- 5. PROMPT STARSHIP OPTIMIZADO PARA SSH ---
def configure_starship(target_home, uid, gid):
    print("\n" + "="*70)
    print(" [5/6] CONFIGURANDO STARSHIP PROMPT (SSH ZERO-LATENCY PILL)")
    print("="*70)
    
    star_dir = os.path.join(target_home, ".config")
    os.makedirs(star_dir, exist_ok=True)

    star_toml = """# ==============================================================================
#       PABLOTEC // GCLOUD ORBITAL NODE - STARSHIP CONFIGURATION
# ==============================================================================
# Prompt en capsula continua optimizado para sesiones remotas SSH sin lag
format = \"\"\"
[](fg:#ff007f)\\
$os\\
[⚡ GCLOUD // ORBITAL](bg:#ff007f fg:#0f0a1c bold)\\
[](fg:#ff007f bg:#1a102f)\\
$directory\\
$git_branch\\
$git_status\\
$cmd_duration\\
[](fg:#1a102f)\\
$status
$character\"\"\"

# Latencia minima sobre red remota
scan_timeout = 10
add_newline = true

[character]
success_symbol = "[└─❯](bold #00f0ff) "
error_symbol = "[└─❯](bold #ff0055) "

[directory]
style = "bg:#1a102f fg:#00f0ff bold"
format = "[ 📁 $path ]($style)"
truncation_length = 3
truncation_symbol = "…/"

[git_branch]
style = "bg:#1a102f fg:#a855f7 bold"
format = "[│  $branch ]($style)"

[git_status]
style = "bg:#1a102f fg:#ff007f"
format = "[$all_status$ahead_behind ]($style)"
clean = "[✔ ](fg:#00ff9f bg:#1a102f)"
modified = "[* ](fg:#ffe600 bg:#1a102f)"
staged = "[+ ](fg:#00ff9f bg:#1a102f)"

[cmd_duration]
min_time = 2_000
style = "bg:#1a102f fg:#ffe600"
format = "[│ ⏱ $duration ]($style)"

[status]
disabled = false
format = "[✖ CODE: $status ](bold #ff0055)"

[memory_usage]
disabled = true
[kubernetes]
disabled = true
[gcloud]
disabled = true
"""
    dest = os.path.join(star_dir, "starship.toml")
    snapshot_file(dest)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(star_toml)
    fix_ownership(dest, uid, gid)
    print("  [OK] Starship configurado con indicador Cloud y capsula continua.")

# --- 6. CONFIGURACION DE BASHRC Y UTILIDADES CLOUD ---
def configure_bashrc(target_home, uid, gid):
    print("\n" + "="*70)
    print(" [6/6] ACTUALIZANDO BASHRC Y ARSENAL DE COMANDOS DE SERVIDOR")
    print("="*70)
    
    # 1. Suprimir el mensaje motd ruidoso de Debian
    hush_file = os.path.join(target_home, ".hushlogin")
    snapshot_file(hush_file)
    if not os.path.exists(hush_file):
        with open(hush_file, "w") as f:
            f.write("")
        fix_ownership(hush_file, uid, gid)

    # 2. Configurar autocompletado insensible a mayusculas
    inputrc = os.path.join(target_home, ".inputrc")
    snapshot_file(inputrc)
    with open(inputrc, "w") as f:
        f.write("set completion-ignore-case on\nset show-all-if-ambiguous on\n")
    fix_ownership(inputrc, uid, gid)

    bashrc_path = os.path.join(target_home, ".bashrc")
    
    # Crear backup si no existe
    backup_path = os.path.join(target_home, ".bashrc.pre_gcloud.bak")
    if not os.path.exists(backup_path) and os.path.exists(bashrc_path):
        shutil.copy2(bashrc_path, backup_path)

    cloud_snippet = """
# ==============================================================================
#       PABLOTEC // GCLOUD ORBITAL NODE ENVIRONMENT CONFIGURATION
# ==============================================================================

# Variables de entorno base
export EDITOR="micro"
export VISUAL="micro"
export BAT_THEME="Dracula"
if locale -a 2>/dev/null | grep -qiE '^en_US\\.utf-?8$'; then
    export LANG="en_US.UTF-8"
else
    export LANG="C.UTF-8"
fi

# Asegurar ~/.local/bin en PATH
export PATH="$HOME/.local/bin:$PATH"

# Alias modernos en Rust / Go
if command -v eza >/dev/null 2>&1; then
    alias ls='eza --icons=always --group-directories-first'
    alias ll='eza -la --icons=always --git --group-directories-first'
    alias la='eza -a --icons=always --group-directories-first'
    alias lt='eza --tree --level=2 --icons=always'
    alias tree='eza --tree --icons=always'
    export EZA_COLORS="di=1;35:ex=1;36:ln=1;33:*.sh=1;36:*.py=1;33:*.json=33:*.toml=33:*.yaml=33:*.yml=33:*.md=1;32:*.zip=1;31:*.tar=1;31:*.gz=1;31"
fi

# Batcat compatibilidad
if command -v batcat >/dev/null 2>&1; then
    alias cat='batcat --paging=never'
    alias preview='batcat'
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat --paging=never'
    alias preview='bat'
fi

alias nano='micro'
alias cls='clear'
if command -v fdfind >/dev/null 2>&1 && ! command -v fd >/dev/null 2>&1; then
    alias fd='fdfind'
fi
alias update='sudo apt update && sudo apt upgrade -y'

# --- COMANDOS DE ADMINISTRACION DE SERVIDOR CLOUD ---

# Ver puertos y servidores a la escucha
ports() {
    echo -e "\\e[1;36m=== PUERTOS Y SOCKETS EN ESCUCHA (TCP/UDP) ===\\e[0m"
    ss -tulwn | sed -E \
        -e 's/^(tcp|udp)/\\x1b[1;35m\\1\\x1b[0m/' \
        -e 's/(LISTEN)/\\x1b[1;32m\\1\\x1b[0m/'
}

# Ver IPs (Interna de Google VPC y Publica externa)
myip() {
    local int_ip=$(hostname -I 2>/dev/null | awk '{print $1}')
    local ext_ip=$(curl -s -m 1 -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/network-interfaces/0/access-configs/0/external-ip 2>/dev/null || curl -s -m 2 https://ifconfig.me 2>/dev/null || curl -s -m 2 https://api.ipify.org 2>/dev/null || echo "No disponible")
    echo -e "\\e[1;35m┌── [\\e[1;36m DIRECCIONES DE RED GCLOUD \\e[1;35m] ──────────────────────────\\e[0m"
    echo -e "\\e[1;35m├── \\e[1;32m󰩟 IP Privada (VPC Interna):\\e[0m ${int_ip:-Desconocida}"
    echo -e "\\e[1;35m└── \\e[1;36m🌐 IP Publica (Internet):    \\e[0m ${ext_ip}"
}

# Monitor rapido de salud del servidor en 1 linea
health() {
    echo -e "\\e[1;36m=== TELEMETRIA DE RECURSOS DEL SERVIDOR ===\\e[0m"
    local load=$(uptime | awk -F'load average:' '{print $2}' | xargs)
    local mem=$(free -m | awk '/Mem:/ {printf "RAM: %dMB / %dMB (%.1f%%)", $3, $2, $3*100/$2}')
    local swp=$(free -m | awk '/Swap:/ {if ($2>0) printf " | SWAP: %dMB / %dMB (%.1f%%)", $3, $2, $3*100/$2; else printf " | SWAP: Inactivo"}')
    local dsk=$(df -h / | awk 'NR==2 {printf " | DISCO (/): %s / %s (%s)", $3, $2, $5}')
    echo -e "\\e[1;33m⚡ Carga CPU:\\e[0m ${load}"
    echo -e "\\e[1;32m󰍛 Memoria:\\e[0m   ${mem}${swp}"
    echo -e "\\e[1;35m󰋊 Disco:\\e[0m     ${dsk}"
}

# Descompresor universal
extract() {
    if [ ! -f "$1" ]; then
        echo -e "\\e[1;31mError:\\e[0m '$1' no es un archivo valido"
        return 1
    fi
    case "$1" in
        *.tar.bz2)   tar -xjf "$1"    ;;
        *.tar.gz)    tar -xzf "$1"    ;;
        *.tar.xz)    tar -xJf "$1"    ;;
        *.tar)       tar -xf "$1"     ;;
        *.gz)        gunzip "$1"      ;;
        *.zip)       unzip "$1"       ;;
        *.7z)        7z x "$1"        ;;
        *)           echo "Formato '$1' no soportado" ; return 1 ;;
    esac
}

# Consulta del clima estilizada en paleta Cyberpunk
weather() {
    local loc="${1:-}"
    local cols=$(tput cols 2>/dev/null || echo 128)
    local q="m1FQ"
    [ "$cols" -lt 126 ] && q="m1nFQ"
    [ "$cols" -lt 65 ] && q="0mQ"

    curl -s "wttr.in/${loc}?${q}" 2>/dev/null | sed -E \
        -e 's/([─┌┐└┘├┤┬┴┼│]+)/\\x1b[1;35m\\1\\x1b[0m/g' \
        -e 's/\\b(Morning|Noon|Evening|Night)\\b/\\x1b[1;36m\\1\\x1b[0m/g' \
        -e 's/\\b([A-Z][a-z]{2} [0-9]{1,2} [A-Z][a-z]{2})\\b/\\x1b[1;31m\\1\\x1b[0m/g' \
        -e 's/\\b(Sunny|Clear|Partly cloudy|Cloudy|Overcast|Patchy rain|Light rain|Moderate rain|Heavy rain|Fog|Mist)\\b/\\x1b[1;36m\\1\\x1b[0m/g' || curl -s "wttr.in/${loc}?0Q"
}

# --- INTEGRACION DE HERRAMIENTAS INTERACTIVAS (AUTO-CACHE TURBO: 1.5ms) ---
_zo_cache="$HOME/.cache/zoxide_init.bash"
if [[ -f "$_zo_cache" && ! "$(command -v zoxide)" -nt "$_zo_cache" ]]; then
    source "$_zo_cache"
elif command -v zoxide >/dev/null 2>&1; then
    mkdir -p "$HOME/.cache"
    zoxide init bash > "$_zo_cache"
    source "$_zo_cache"
fi
unset _zo_cache

_starship_cache="$HOME/.cache/starship_init.bash"
if [[ -f "$_starship_cache" && ! "$(command -v starship)" -nt "$_starship_cache" ]]; then
    source "$_starship_cache"
elif command -v starship >/dev/null 2>&1; then
    mkdir -p "$HOME/.cache"
    export STARSHIP_LOG="error"
    starship init bash --print-full-init > "$_starship_cache"
    source "$_starship_cache"
fi
unset _starship_cache

# FZF Cyberpunk Theme & Keybindings Cloud
export FZF_DEFAULT_OPTS="--height 50% --layout=reverse --border --color=bg+:#1a102f,bg:#0d0a1a,spinner:#00ff9f,hl:#ff0055,fg:#e0f7fa,header:#00f0ff,info:#ffe600,pointer:#00ff9f,marker:#00ff9f,fg+:#ffffff,prompt:#00f0ff,hl+:#ff0055"
_fd_cmd=""
if command -v fdfind >/dev/null 2>&1; then
    _fd_cmd="fdfind"
elif command -v fd >/dev/null 2>&1; then
    _fd_cmd="fd"
fi
if [ -n "$_fd_cmd" ]; then
    _fzf_excludes="--exclude .git --exclude node_modules --exclude .cache"
    export FZF_DEFAULT_COMMAND="$_fd_cmd --type f --strip-cwd-prefix --hidden $_fzf_excludes"
    export FZF_CTRL_T_COMMAND="$FZF_DEFAULT_COMMAND"
    export FZF_ALT_C_COMMAND="$_fd_cmd --type d --strip-cwd-prefix --hidden $_fzf_excludes"
    unset _fzf_excludes
fi
unset _fd_cmd

# Previsualizacion en vivo con batcat/bat (archivos) y eza (directorios)
_bat_cmd=""
if command -v batcat >/dev/null 2>&1; then
    _bat_cmd="batcat"
elif command -v bat >/dev/null 2>&1; then
    _bat_cmd="bat"
fi
if [ -n "$_bat_cmd" ]; then
    export FZF_CTRL_T_OPTS="--exact --preview '$_bat_cmd --style=numbers --color=always --line-range :300 {} 2>/dev/null || cat {}' --preview-window=right:60%:wrap"
fi
unset _bat_cmd
if command -v eza >/dev/null 2>&1; then
    export FZF_ALT_C_OPTS="--exact --preview 'eza --tree --icons -L 2 {} 2>/dev/null' --preview-window=right:50%"
fi

if [ -f /usr/share/doc/fzf/examples/key-bindings.bash ]; then
    source /usr/share/doc/fzf/examples/key-bindings.bash
fi
if [ -f /usr/share/doc/fzf/examples/completion.bash ]; then
    source /usr/share/doc/fzf/examples/completion.bash
fi

# --- BOOTLOADER INTERACTIVO CLOUD ---
if [[ $- == *i* ]]; then
    local_ip=$(hostname -I 2>/dev/null | awk '{print $1}')
    echo -e "\\e[1;35m┌── [\\e[1;36m ⚡ PABLOTEC // GCLOUD ORBITAL NODE \\e[1;35m] ────────────────────────────────────────\\e[0m"
    echo -e "\\e[1;35m├── \\e[1;33m📡 GRID: ORBITAL_UPLINK // SECTOR: CYBERSPACE-RELAY // PROTOCOL: ICE-SECURE\\e[0m"
    echo -e "\\e[1;35m└── \\e[1;32m🌐 VPC: ${local_ip:-10.x.x.x} // STATUS: ONLINE // ICE_FIREWALL: ARMED\\e[0m\\n"
    if command -v fastfetch >/dev/null 2>&1; then
        fastfetch
    fi
    unset local_ip
fi
"""
    # Leer contenido previo y anexar solo si no esta ya instalado
    current_bashrc = ""
    if os.path.exists(bashrc_path):
        with open(bashrc_path, "r", encoding="utf-8", errors="ignore") as f:
            current_bashrc = f.read()

    marker = "# PABLOTEC // GCLOUD ORBITAL NODE ENVIRONMENT CONFIGURATION"
    if marker in current_bashrc:
        print("  -> Actualizando configuracion previa en .bashrc...")
        # Reemplazar bloque
        idx = current_bashrc.find(marker)
        base_content = current_bashrc[:idx].rstrip()
        final_content = base_content + "\n" + cloud_snippet
    else:
        print("  -> Anexando suite y bootloader en .bashrc...")
        final_content = current_bashrc.rstrip() + "\n" + cloud_snippet

    with open(bashrc_path, "w", encoding="utf-8") as f:
        f.write(final_content)
    fix_ownership(bashrc_path, uid, gid)

    # Pre-generar cache de starship y zoxide para inicio instantaneo (< 2 ms)
    cache_dir = os.path.join(target_home, ".cache")
    os.makedirs(cache_dir, exist_ok=True)
    if shutil.which("starship"):
        subprocess.run(f"starship init bash --print-full-init > '{cache_dir}/starship_init.bash'", shell=True, check=False)
    if shutil.which("zoxide"):
        subprocess.run(f"zoxide init bash > '{cache_dir}/zoxide_init.bash'", shell=True, check=False)
    fix_ownership(cache_dir, uid, gid)

    print("  [OK] .bashrc configurado con exito (Caché Turbo generada).")

# --- 7. RESTAURAR TERMINAL POR DEFECTO DE DEBIAN ---
def restore_default(target_home, uid, gid):
    print("\n" + "="*70)
    print("      RESTAURANDO TERMINAL POR DEFECTO DE DEBIAN (MODO FABRICA)")
    print("="*70)

    # 1. Restaurar .bashrc
    bashrc_path = os.path.join(target_home, ".bashrc")
    backup_path = os.path.join(target_home, ".bashrc.pre_gcloud.bak")
    marker = "# PABLOTEC // GCLOUD ORBITAL NODE ENVIRONMENT CONFIGURATION"

    if os.path.exists(backup_path):
        print("  -> Restaurando .bashrc desde copia de seguridad original...", flush=True)
        shutil.copy2(backup_path, bashrc_path)
        fix_ownership(bashrc_path, uid, gid)
        print("  [OK] .bashrc restaurado desde backup.")
    elif os.path.exists(bashrc_path):
        with open(bashrc_path, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        if marker in c:
            print("  -> Limpiando bloque de configuraciones de .bashrc...", flush=True)
            idx = c.find(marker)
            clean_content = c[:idx].rstrip() + "\n"
            with open(bashrc_path, "w", encoding="utf-8") as f:
                f.write(clean_content)
            fix_ownership(bashrc_path, uid, gid)
            print("  [OK] Bloque Orbital eliminado de .bashrc.")

    # 2. Restaurar MOTD oficial de Debian (eliminar .hushlogin)
    hush_file = os.path.join(target_home, ".hushlogin")
    if os.path.exists(hush_file):
        restore_or_remove(hush_file)
        print("  [OK] Mensaje de bienvenida oficial de Debian (MOTD) reactivado.")

    # 3. Eliminar configuracion de autocompletado .inputrc
    inputrc = os.path.join(target_home, ".inputrc")
    if os.path.exists(inputrc):
        restore_or_remove(inputrc)
        print("  [OK] .inputrc eliminado (comportamiento estandar recuperado).")

    # 4. Eliminar configuraciones de Starship, Fastfetch y Micro
    star_file = os.path.join(target_home, ".config", "starship.toml")
    if os.path.exists(star_file):
        restore_or_remove(star_file)
        print("  [OK] Prompt Starship desactivado (vuelve prompt Debian original).")

    ff_file = os.path.join(target_home, ".config", "fastfetch", "config.jsonc")
    if os.path.exists(ff_file):
        restore_or_remove(ff_file)
        print("  [OK] Configuracion de Fastfetch eliminada.")

    micro_theme = os.path.join(target_home, ".config", "micro", "colorschemes", "cyberpunk.micro")
    if os.path.exists(micro_theme):
        restore_or_remove(micro_theme)
        print("  [OK] Tema Cyberpunk de Micro eliminado.")

    micro_settings = os.path.join(target_home, ".config", "micro", "settings.json")
    if os.path.exists(micro_settings):
        restore_or_remove(micro_settings)
        print("  [OK] Ajustes de Micro eliminados.")

    # 5. Eliminar cache de Starship y Zoxide
    for cache_f in ["starship_init.bash", "zoxide_init.bash"]:
        cf_path = os.path.join(target_home, ".cache", cache_f)
        if os.path.exists(cf_path):
            try:
                os.remove(cf_path)
                print(f"  [OK] Archivo de cache {cache_f} eliminado.")
            except Exception:
                pass

    print("\n" + "="*70)
    print("  [✔] TERMINAL RESTAURADA CON EXITO AL ESTADO POR DEFECTO")
    print("="*70)
    print(" Para ver tu terminal clasica de inmediato, ejecuta:")
    print("     source ~/.bashrc")
    print(" O abre una nueva conexion SSH.")
    print("="*70 + "\n")

# --- FUNCION PRINCIPAL ---
def main():
    ensure_root()
    username, home_dir, uid, gid = get_target_user_info()

    # Opciones por argumentos de linea de comandos
    if any(arg in sys.argv for arg in ["--restore", "--default", "--uninstall", "-r"]):
        restore_default(home_dir, uid, gid)
        return

    if any(arg in sys.argv for arg in ["--install", "-y", "--yes"]):
        choice = "1"
    else:
        print("\n" + "#"*70)
        print("      PABLOTEC // DESPLIEGUE GCLOUD ORBITAL NODE (DEBIAN 13)")
        print("#"*70)
        print(f" -> Operador:        {username}")
        print(f" -> Matriz Home:     {home_dir}")
        print(f" -> Sector Grid:     ORBITAL-RELAY // NIGHT_CITY_CLOUD")
        print(f" -> Nodo de Enlace:  CYBER_DECK_MAINFRAME (Debian 13)")
        print("#"*70)
        print("\n¿Que deseas hacer en este nodo Cloud?")
        print("  [1] Instalar / Actualizar entorno Cloud Orbital (Por defecto)")
        print("  [2] Restaurar terminal por defecto de Debian (Desinstalar configuraciones)")
        print("  [3] Salir")

        try:
            choice = input("\nElige una opcion [1/2/3] (Por defecto 1): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nOperacion cancelada.")
            return

    if choice in ("", "1"):
        try:
            configure_swap()
            install_system_packages()
            configure_micro(home_dir, uid, gid)
            configure_fastfetch(home_dir, uid, gid)
            configure_starship(home_dir, uid, gid)
            configure_bashrc(home_dir, uid, gid)

            print("\n" + "="*70)
            print("  [✔] INSTALACION COMPLETADA CON EXITO EN EL NODO CLOUD")
            print("="*70)
        except Exception as e:
            print(f"\n[!] ERROR inesperado durante la instalacion: {e}")
            print(" -> Ejecutando rollback de seguridad para dejar la terminal como estaba...")
            restore_default(home_dir, uid, gid)
            sys.exit(1)
        print(" Para aplicar los cambios de inmediato en tu sesion actual, ejecuta:")
        print("     source ~/.bashrc")
        print(" O inicia una nueva sesion SSH para ver el nuevo bootloader y telemetria.")
        print("="*70 + "\n")
    elif choice == "2":
        restore_default(home_dir, uid, gid)
    else:
        print("Operacion cancelada.")

if __name__ == "__main__":
    main()
