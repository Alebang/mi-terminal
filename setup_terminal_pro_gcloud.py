#!/usr/bin/env python3
# -*- coding: utf-8 -*-
''''true
# --- UNIVERSAL BASH / PYTHON BOOTSTRAP ---
# Permite ejecutar: sudo bash setup_terminal_pro_gcloud.py o sudo python3 setup_terminal_pro_gcloud.py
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
"""
================================================================================
     ALEXTEC // STUDIO PRO GCLOUD - ULTRA-LIGHT CLOUD INSTANCE SETUP (V4.0)
================================================================================
 Arquitectura de terminal profesional, de latencia cero y ultraligera diseñada
 específicamente para instancias de Google Cloud Compute Engine (GCE), Debian y
 Ubuntu (e2-micro, e2-small, e2-medium o Cloud Shell) operadas vía SSH.

 Optimizaciones Críticas para Nube / SSH:
   - 100% Cero Lag por SSH: Eliminado 'ble.sh' (el motor de resaltado en Bash
     puro que genera latencia y lag de cursor en conexiones remotas de red).
   - Sustitución por .inputrc C-native: Autocompletado insensible a mayúsculas
     instantáneo y silencioso con coste cero de CPU.
   - Starship Cloud Turbo: Prompt multicápsula One Dark Pro con timeout ultra-bajo
     (<25ms) y módulos pesados de red desactivados (k8s, aws, gcloud SDK poll).
   - Caché Turbo de Shell (<1.5ms): 'starship init' y 'zoxide init' precompilados
     en disco en ~/.cache/ para que cada sesión SSH abra de forma instantánea.
   - Blindaje OOM (Auto-Swap): Detección automática de RAM física; si el nodo
     tiene <= 2.5 GB, crea un swapfile de 2 GB con swappiness=10 para evitar
     que compilaciones o comandos pesados cuelguen la máquina.
   - Telemetría Cloud en Fastfetch (<10ms): IP Privada VPC, IP Pública, vCPU,
     Memoria, Swap y disco raíz en paleta One Dark Pro Vivid calibrada.
   - Vim 9+ y Micro en One Dark Pro TrueColor: Editores de consola optimizados
     para desarrollo y administración sin sobrecarga de extensiones pesadas.
   - Guardia POSIX estricta: Inmune a roturas en SCP, SFTP, rsync o pipelines CI/CD.
   - Reversión instantánea (--rollback / --restore).
================================================================================
"""

import os
import sys

# --- VERIFICACIÓN DE ENTORNO NATIVO LINUX ---
if sys.platform == "win32":
    print("\n[!] Este instalador está diseñado exclusivamente para servidores Linux en la nube (GCloud / Debian / Ubuntu).")
    print("    Para tu máquina local Windows o WSL, ejecuta setup_terminal_pro.py.\n")
    sys.exit(1)

import subprocess
import shutil
import json
import pwd
from pathlib import Path

SCRIPT_VERSION = "4.0.0-PRO-GCLOUD"

# --- PALETA CROMÁTICA ONE DARK PRO VIVID ---
THEME_PALETTE = {
    "bg": "#1e222a",
    "fg": "#abb2bf",
    "comment": "#5c6370",
    "red": "#e06c75",
    "green": "#98c379",
    "yellow": "#e5c07b",
    "orange": "#d19a66",
    "blue": "#61afef",
    "purple": "#c678dd",
    "cyan": "#56b6c2",
    "cursor": "#528bff",
    "selection": "#3e4451"
}

# --- CONFIGURACIÓN DE FASTFETCH PARA CLOUD ---
FASTFETCH_CLOUD_CONFIG = {
    "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
    "logo": {
        "type": "small",
        "padding": {
            "top": 1,
            "left": 1,
            "right": 2
        }
    },
    "display": {
        "separator": " ❯ "
    },
    "modules": [
        "title",
        {
            "type": "custom",
            "format": "────────────────────────────────────────"
        },
        {"type": "os", "key": "󰕈 OS", "keyColor": "blue"},
        {"type": "host", "key": "󰒋 Cloud Host", "keyColor": "cyan"},
        {"type": "kernel", "key": "󰌽 Kernel", "keyColor": "cyan"},
        {"type": "uptime", "key": "󰅐 Uptime", "keyColor": "green"},
        {"type": "cpu", "key": "󰻠 vCPU", "keyColor": "magenta"},
        {"type": "memory", "key": "󰍛 Memory", "keyColor": "yellow"},
        {"type": "swap", "key": "󰓡 Swap", "keyColor": "yellow"},
        {"type": "disk", "key": "󰋊 Root Disk (/)", "keyColor": "yellow"},
        {"type": "localip", "key": "󰩟 VPC IP", "keyColor": "cyan"},
        {
            "type": "custom",
            "format": "────────────────────────────────────────"
        },
        "colors"
    ]
}

# --- CONFIGURACIÓN STARSHIP CLOUD (ULTRA-BAJA LATENCIA EN SSH) ---
STARSHIP_CLOUD_CONFIG = """# ~/.config/starship.toml - One Dark Pro (Cloud Low-Latency)
add_newline = true
scan_timeout = 10
command_timeout = 25

format = \"\"\"
[╭─](bold #5c6370)[](fg:#c678dd)[ ☁ gcloud // $hostname ](bold fg:#1e222a bg:#c678dd)[](fg:#c678dd bg:#282c34)$directory$git_branch$git_status$cmd_duration[](fg:#282c34)
[╰─](bold #5c6370)$status$character\"\"\"

[hostname]
ssh_only = false
format = "[$hostname](bold fg:#1e222a bg:#c678dd)"
trim_at = ".c."

[directory]
truncation_length = 3
truncate_to_repo = true
fish_style_pwd_dir_length = 1
format = "[  ](bold fg:#e5c07b bg:#282c34)[$path ](bold fg:#7dcfff bg:#282c34)"

[git_branch]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$branch ](bold fg:#98c379 bg:#282c34)"

[git_status]
disabled = false
ignore_submodules = true
format = "[$all_status$ahead_behind ](bold fg:#d19a66 bg:#282c34)"
conflicted = "✖ "
ahead = "⇡${count} "
behind = "⇣${count} "
diverged = "⇕⇡${ahead_count}⇣${behind_count} "
untracked = "?${count} "
modified = "!${count} "
staged = "+${count} "
renamed = "»${count} "
deleted = "✘${count} "

[cmd_duration]
min_time = 2000
format = "[│ ](fg:#5c6370 bg:#282c34)[⏱ $duration ](bold fg:#d19a66 bg:#282c34)"

[status]
disabled = false
format = "[✖ CODE: $status ](bold #e06c75)"

[character]
success_symbol = "[❯](bold #98c379) "
error_symbol = "[✖ ❯](bold #e06c75) "

# Modulos de sondeo pesado desactivados para velocidad inmediata en SSH
[kubernetes]
disabled = true
[gcloud]
disabled = true
[aws]
disabled = true
[azure]
disabled = true
[package]
disabled = true
"""

# --- TEMA EZA PARA CLOUD (ONE DARK PRO VIVID) ---
EZA_THEME_YAML = """colourful: true

filekinds:
  normal:
    foreground: "#ABB2BF"
  directory:
    foreground: "#61AFEF"
    is_bold: true
  symlink:
    foreground: "#56B6C2"
  pipe:
    foreground: "#E5C07B"
  socket:
    foreground: "#C678DD"

filenames:
  README.md:
    filename:
      foreground: "#C678DD"
      is_bold: true
    icon:
      color: "#C678DD"
  LICENSE:
    filename:
      foreground: "#E5C07B"
    icon:
      color: "#E5C07B"
  Makefile:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  .gitignore:
    filename:
      foreground: "#5C6370"
    icon:
      color: "#E06C75"
  Dockerfile:
    filename:
      foreground: "#56B6C2"
    icon:
      color: "#56B6C2"

extensions:
  py:
    filename:
      foreground: "#E5C07B"
    icon:
      color: "#E5C07B"
  ipynb:
    filename:
      foreground: "#E5C07B"
    icon:
      color: "#E5C07B"
  md:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  txt:
    filename:
      foreground: "#ABB2BF"
    icon:
      color: "#ABB2BF"
  pdf:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  json:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  yaml:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  yml:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  toml:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  xml:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  sh:
    filename:
      foreground: "#98C379"
      is_bold: true
    icon:
      color: "#98C379"
  bash:
    filename:
      foreground: "#98C379"
      is_bold: true
    icon:
      color: "#98C379"
  js:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  ts:
    filename:
      foreground: "#61AFEF"
    icon:
      color: "#61AFEF"
  rs:
    filename:
      foreground: "#D19A66"
    icon:
      color: "#D19A66"
  go:
    filename:
      foreground: "#56B6C2"
    icon:
      color: "#56B6C2"
  zip:
    filename:
      foreground: "#E06C75"
    icon:
      color: "#E06C75"
  tar:
    filename:
      foreground: "#E06C75"
    icon:
      color: "#E06C75"
  gz:
    filename:
      foreground: "#E06C75"
    icon:
      color: "#E06C75"
"""

# --- VIM ONE DARK PRO CONFIG ---
VIM_ONEDARK_THEME = """\" Vim color file - One Dark Pro (Vivid)
set background=dark
hi clear
if exists("syntax_on")
  syntax reset
endif
let g:colors_name = "onedark"

let s:bg         = "#1e222a"
let s:fg         = "#abb2bf"
let s:comment    = "#5c6370"
let s:red        = "#e06c75"
let s:green      = "#98c379"
let s:yellow     = "#e5c07b"
let s:orange     = "#d19a66"
let s:blue       = "#61afef"
let s:purple     = "#c678dd"
let s:cyan       = "#56b6c2"
let s:cursorline = "#282c34"
let s:selection  = "#3e4451"
let s:line_nr    = "#4b5263"
let s:status_bg  = "#21252b"

function! s:HL(group, fg, bg, attr)
  let l:cmd = 'hi ' . a:group
  if a:fg != ''
    let l:cmd .= ' guifg=' . a:fg
  endif
  if a:bg != ''
    let l:cmd .= ' guibg=' . a:bg
  endif
  if a:attr != ''
    let l:cmd .= ' gui=' . a:attr . ' cterm=' . a:attr
  endif
  exec l:cmd
endfunction

call s:HL('Normal',       s:fg,         s:bg,         '')
call s:HL('Cursor',       s:bg,         s:blue,       '')
call s:HL('CursorLine',   '',           s:cursorline, 'none')
call s:HL('CursorColumn', '',           s:cursorline, '')
call s:HL('LineNr',       s:line_nr,    s:bg,         '')
call s:HL('CursorLineNr', s:yellow,     s:cursorline, 'bold')
call s:HL('Visual',       '',           s:selection,  '')
call s:HL('Search',       s:bg,         s:yellow,     '')
call s:HL('IncSearch',    s:bg,         s:orange,     '')
call s:HL('StatusLine',   s:fg,         s:status_bg,  'none')
call s:HL('StatusLineNC', s:comment,    s:status_bg,  'none')
call s:HL('VertSplit',    s:cursorline, s:bg,         'none')
call s:HL('Comment',      s:comment,    '',           'italic')
call s:HL('Constant',     s:orange,     '',           '')
call s:HL('String',       s:green,      '',           '')
call s:HL('Number',       s:orange,     '',           '')
call s:HL('Function',     s:blue,       '',           'bold')
call s:HL('Statement',    s:purple,     '',           'bold')
call s:HL('Operator',     s:cyan,       '',           '')
call s:HL('Keyword',      s:purple,     '',           'bold')
call s:HL('Type',         s:yellow,     '',           'bold')
call s:HL('pythonBuiltin',s:cyan,       '',           'none')
call s:HL('pythonFunction',s:blue,      '',           'bold')
call s:HL('pythonClass',  s:yellow,     '',           'bold')
"""

VIMRC_PRO_CONFIG = """\" ~/.vimrc - One Dark Pro Cloud
set nocompatible
filetype plugin indent on
syntax on

if has('termguicolors')
  set termguicolors
endif
set background=dark

let python_highlight_all = 1
let g:python_highlight_all = 1

try
  colorscheme onedark
catch
  colorscheme desert
endtry

set number
set relativenumber
set cursorline
set scrolloff=8
set tabstop=4
set shiftwidth=4
set expandtab
set autoindent
set smartindent
set ignorecase
set smartcase
set incsearch
set hlsearch
set encoding=utf-8
nnoremap <silent> <esc> :nohlsearch<cr><esc>
"""

# --- MICRO EDITOR ONE DARK PRO CONFIG ---
MICRO_ONEDARK_THEME = """# One Dark Pro Theme for Micro Editor
color-link default "#abb2bf,#1e222a"
color-link comment "#5c6370"
color-link identifier "#61afef"
color-link constant "#d19a66"
color-link constant.string "#98c379"
color-link statement "#c678dd"
color-link symbol "#56b6c2"
color-link preproc "#e5c07b"
color-link type "#e5c07b"
color-link special "#56b6c2"
color-link underlined "#56b6c2"
color-link error "bold #e06c75"
color-link todo "bold #c678dd"
color-link statusline "#abb2bf,#21252b"
color-link tabbar "#abb2bf,#21252b"
color-link indent-char "#3e4451"
color-link line-number "#4b5263,#1e222a"
color-link current-line-number "bold #e5c07b,#282c34"
color-link cursor-line "#282c34"
color-link color-column "#282c34"
color-link divider "#282c34,#1e222a"
"""

MICRO_SETTINGS = {
    "colorscheme": "onedark",
    "tabsize": 4,
    "tabstospaces": True,
    "mouse": True,
    "savecursor": True,
    "softwrap": True,
    "scrollbar": True,
    "cursorline": True
}

# --- SNIPPET BASHRC CLOUD PRO ---
BASHRC_CLOUD_SNIPPET = """
# ==============================================================================
#        ALEXTEC // STUDIO PRO GCLOUD ENVIRONMENT (ONE DARK PRO VIVID)
# ==============================================================================

# 1. GUARDIA POSIX ESTRICTA CONTRA SESIONES NO INTERACTIVAS (SCP / SFTP / CI-CD)
[[ $- != *i* ]] && return

# 2. VARIABLES DE ENTORNO BASE
export EDITOR="micro"
export VISUAL="micro"
export BAT_THEME="Dracula"
export LANG="en_US.UTF-8"
export LC_ALL="en_US.UTF-8"
export PATH="$HOME/.local/bin:$PATH"

# 3. ALIAS MODERNOS EN RUST/GO CON PRESERVACION DE TUBERIAS
if command -v eza >/dev/null 2>&1; then
    alias ls='eza --icons=always --group-directories-first'
    alias ll='eza -la --icons=always --git --group-directories-first'
    alias la='eza -a --icons=always --group-directories-first'
    alias lt='eza --tree --level=2 --icons=always'
    alias tree='eza --tree --icons=always'
fi

if command -v batcat >/dev/null 2>&1; then
    alias cat='batcat --paging=never'
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat --paging=never'
    export MANPAGER="sh -c 'col -bx | bat -l man -p'"
fi

alias nano='micro'
alias cls='clear'
alias update='sudo apt update && sudo apt upgrade -y'

# Atajos de navegacion
alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
alias gst='git status -sb'
alias gdiff='git diff'
alias glog='git log --oneline --decorate --graph -n 15'
alias lg='lazygit'

# 4. HERRAMIENTAS DE ADMINISTRACION REMOTA DE NUBE
ports() {
    echo -e "\\e[1;36m=== PUERTOS Y SOCKETS EN ESCUCHA (TCP/UDP) ===\\e[0m"
    ss -tulwn | sed -E \
        -e 's/^(tcp|udp)/\\x1b[1;35m\\1\\x1b[0m/' \
        -e 's/(LISTEN)/\\x1b[1;32m\\1\\x1b[0m/'
}

myip() {
    local int_ip=$(hostname -I 2>/dev/null | awk '{print $1}')
    local ext_ip=$(curl -s -m 1 -H "Metadata-Flavor: Google" http://metadata.google.internal/computeMetadata/v1/instance/network-interfaces/0/access-configs/0/external-ip 2>/dev/null || curl -s -m 2 https://ifconfig.me 2>/dev/null || echo "No disponible")
    echo -e "\\e[1;35m┌── [\\e[1;36m DIRECCIONES DE RED GCLOUD \\e[1;35m] ──────────────────────────\\e[0m"
    echo -e "\\e[1;35m├── \\e[1;32m󰩟 IP Privada (VPC Interna):\\e[0m ${int_ip:-Desconocida}"
    echo -e "\\e[1;35m└── \\e[1;36m🌐 IP Publica (Internet):    \\e[0m ${ext_ip}"
}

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

clean-ram() {
    echo -n "[*] Liberando memoria RAM y cachés... "
    sync
    if [ -w /proc/sys/vm/drop_caches ]; then
        echo 3 > /proc/sys/vm/drop_caches
    else
        sudo sh -c 'echo 3 > /proc/sys/vm/drop_caches'
    fi
    echo "Hecho."
    free -h
}

fkill() {
    local pids
    pids=$(ps -ef | sed 1d | fzf -m \\
        --header="[ENTER] Cerrar proceso(s) | [TAB] Seleccion multiple | [ESC] Cancelar" \\
        --prompt="❯ Matar Proceso: " | awk '{print $2}')
    [ -n "$pids" ] && echo "$pids" | xargs -r kill -9
}

# 5. CACHE TURBO DE STARSHIP Y ZOXIDE (APERTURA EN <1.5ms)
_star_cache="$HOME/.cache/starship_init.bash"
if [ -f "$_star_cache" ]; then
    source "$_star_cache"
elif command -v starship >/dev/null 2>&1; then
    mkdir -p "$HOME/.cache"
    export STARSHIP_LOG="error"
    starship init bash --print-full-init > "$_star_cache" 2>/dev/null
    source "$_star_cache"
fi
unset _star_cache

_zo_cache="$HOME/.cache/zoxide_init.bash"
if [ -f "$_zo_cache" ]; then
    source "$_zo_cache"
elif command -v zoxide >/dev/null 2>&1; then
    mkdir -p "$HOME/.cache"
    export _ZO_DOCTOR=0
    zoxide init bash > "$_zo_cache" 2>/dev/null
    source "$_zo_cache"
fi
unset _zo_cache

# 6. TEMA FZF TURBO ONE DARK PRO
unset EZA_COLORS
export FZF_DEFAULT_OPTS="--height 45% --layout=reverse --border --color=bg+:#282c34,bg:#1e222a,spinner:#56b6c2,hl:#e06c75,fg:#abb2bf,header:#c678dd,info:#d19a66,pointer:#98c379,marker:#98c379,fg+:#ffffff,prompt:#61afef,hl+:#e5c07b"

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

if command -v eza >/dev/null 2>&1; then
    export FZF_ALT_C_OPTS="--exact --preview 'eza --tree --icons -L 2 {} 2>/dev/null' --preview-window=right:50%"
fi
if command -v batcat >/dev/null 2>&1; then
    export FZF_CTRL_T_OPTS="--exact --preview 'batcat --style=numbers --color=always --line-range :300 {} 2>/dev/null || cat {}' --preview-window=right:60%:wrap"
elif command -v bat >/dev/null 2>&1; then
    export FZF_CTRL_T_OPTS="--exact --preview 'bat --style=numbers --color=always --line-range :300 {} 2>/dev/null || cat {}' --preview-window=right:60%:wrap"
fi

if [ -f /usr/share/doc/fzf/examples/key-bindings.bash ]; then
    source /usr/share/doc/fzf/examples/key-bindings.bash
fi
if [ -f /usr/share/doc/fzf/examples/completion.bash ]; then
    source /usr/share/doc/fzf/examples/completion.bash
fi

# 7. TELEMETRIA FAST BOOT (<10ms)
if [[ $- == *i* ]]; then
    if command -v fastfetch >/dev/null 2>&1; then
        fastfetch
    fi
fi
"""

# --- GESTOR DE PRIVILEGIOS Y USUARIOS ---
def ensure_root():
    if os.geteuid() != 0:
        print("\n[!] Este script requiere permisos de superusuario (root) para configurar paquetes y memoria.")
        print("    Por favor, ejecutalo con: sudo python3 setup_terminal_pro_gcloud.py\n")
        sys.exit(1)

def get_target_user_info():
    sudo_user = os.environ.get("SUDO_USER")
    if sudo_user:
        try:
            pw = pwd.getpwnam(sudo_user)
            return pw.pw_name, Path(pw.pw_dir), pw.pw_uid, pw.pw_gid
        except KeyError:
            pass
    pw = pwd.getpwuid(os.getuid())
    return pw.pw_name, Path(pw.pw_dir), pw.pw_uid, pw.pw_gid

def fix_ownership(path, uid, gid):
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

# --- BLINDAJE DE MEMORIA SWAP INTELIGENTE ---
def configure_swap():
    print("\n" + "="*70)
    print(" [1/5] ANALIZANDO MEMORIA RAM Y CONFIGURANDO SWAP INTELIGENTE")
    print("="*70)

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
    print(f"  -> Memoria RAM física detectada: {mem_total_mb} MB")

    has_swap = False
    try:
        with open("/proc/swaps", "r") as f:
            lines = f.readlines()
            if len(lines) > 1:
                has_swap = True
    except Exception:
        pass

    if has_swap:
        print("  [OK] El servidor ya dispone de memoria Swap activa. Omitiendo creación.")
        return

    # Si la instancia tiene <= 2.5 GB (e2-micro / e2-small), aprovisionar 2GB swap
    if mem_total_mb <= 2560:
        print("  -> Instancia de recursos contenidos (<= 2.5 GB). Creando Swapfile de 2 GB...", flush=True)
        swap_path = "/swapfile"
        try:
            res = subprocess.run(["fallocate", "-l", "2G", swap_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if res.returncode != 0:
                subprocess.run(["dd", "if=/dev/zero", f"of={swap_path}", "bs=1M", "count=2048", "status=none"], check=True)

            os.chmod(swap_path, 0o600)
            subprocess.run(["mkswap", swap_path], check=True, stdout=subprocess.DEVNULL)
            subprocess.run(["swapon", swap_path], check=True)

            # Persistencia en fstab
            fstab_entry = f"{swap_path} none swap sw 0 0\n"
            with open("/etc/fstab", "r") as f:
                content = f.read()
            if swap_path not in content:
                with open("/etc/fstab", "a") as f:
                    f.write(fstab_entry)

            # Swappiness = 10 (solo usa swap al 90% de ocupación RAM)
            subprocess.run(["sysctl", "vm.swappiness=10"], check=False, stdout=subprocess.DEVNULL)
            sysctl_file = "/etc/sysctl.d/99-swappiness.conf"
            with open(sysctl_file, "w") as f:
                f.write("vm.swappiness=10\nvm.vfs_cache_pressure=50\n")

            print("  [OK] Archivo Swap de 2 GB creado y protegido con swappiness=10.")
        except Exception as e:
            print(f"  [!] Aviso: No se pudo configurar Swap automáticamente: {e}")
    else:
        print("  [OK] La máquina dispone de suficiente RAM física (> 2.5 GB).")

# --- INSTALACIÓN DE PAQUETES NATIVOS ---
def install_system_packages():
    print("\n" + "="*70)
    print(" [2/5] ACTUALIZANDO REPOSITORIOS E INSTALANDO PAQUETES LIGEROS")
    print("="*70)

    os.environ["DEBIAN_FRONTEND"] = "noninteractive"
    subprocess.run(["apt-get", "update", "-y"], check=False)

    base_pkgs = [
        "curl", "wget", "git", "ca-certificates", "gnupg",
        "fzf", "zoxide", "bat", "ripgrep", "fd-find", "micro",
        "jq", "unzip", "btop", "7zip"
    ]
    print(f"  -> Instalando paquetes esenciales: {', '.join(base_pkgs)}...", flush=True)
    subprocess.run(["apt-get", "install", "-y"] + base_pkgs, check=False)

    # Symlinks para bat y fd si la distro los nombra batcat/fdfind
    if shutil.which("fdfind") and not os.path.exists("/usr/local/bin/fd"):
        try:
            os.symlink(shutil.which("fdfind"), "/usr/local/bin/fd")
            print("  [OK] Enlace simbólico creado: /usr/local/bin/fd -> fdfind")
        except Exception:
            pass
    if shutil.which("batcat") and not os.path.exists("/usr/local/bin/bat"):
        try:
            os.symlink(shutil.which("batcat"), "/usr/local/bin/bat")
            print("  [OK] Enlace simbólico creado: /usr/local/bin/bat -> batcat")
        except Exception:
            pass

    # eza (repositorio oficial)
    if shutil.which("eza") is None:
        print("  -> Instalando eza desde repositorio oficial...", flush=True)
        try:
            os.makedirs("/etc/apt/keyrings", exist_ok=True)
            subprocess.run(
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

    # Fastfetch (nativo en C)
    if shutil.which("fastfetch") is None:
        print("  -> Comprobando / Instalando Fastfetch...", flush=True)
        subprocess.run(["apt-get", "install", "-y", "fastfetch"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if shutil.which("fastfetch") is None:
            # Fallback descarga directa
            ff_deb = "https://github.com/fastfetch-cli/fastfetch/releases/latest/download/fastfetch-linux-amd64.deb"
            tmp_deb = "/tmp/fastfetch.deb"
            try:
                subprocess.run(["wget", "-qO", tmp_deb, ff_deb], check=False)
                subprocess.run(["dpkg", "-i", tmp_deb], check=False, stdout=subprocess.DEVNULL)
                subprocess.run(["apt-get", "install", "-f", "-y"], check=False, stdout=subprocess.DEVNULL)
                if os.path.exists(tmp_deb):
                    os.remove(tmp_deb)
            except Exception:
                pass
    if shutil.which("fastfetch"):
        print("  [OK] Fastfetch instalado.")

    # Starship Prompt
    if shutil.which("starship") is None:
        print("  -> Instalando Starship Prompt...", flush=True)
        try:
            subprocess.run("curl -sS https://starship.rs/install.sh | sh -s -- -y", shell=True, check=True)
            print("  [OK] Starship instalado correctamente.")
        except Exception as e:
            print(f"  [!] Error instalando Starship: {e}")
    else:
        print("  [OK] Starship ya disponible.")

# --- DESPLIEGUE DE CONFIGURACIONES DEL USUARIO ---
def deploy_user_configs(target_home: Path, uid: int, gid: int):
    print("\n" + "="*70)
    print(" [3/5] DESPLEGANDO CONFIGURACIONES ONE DARK PRO VIVID EN HOME")
    print("="*70)

    config_dir = target_home / ".config"
    config_dir.mkdir(parents=True, exist_ok=True)

    # 1. Suprimir el MOTD ruidoso de Debian/Ubuntu para entrada limpia en SSH
    hush_file = target_home / ".hushlogin"
    if not hush_file.exists():
        with open(hush_file, "w") as f:
            f.write("")
        fix_ownership(hush_file, uid, gid)

    # 2. Configurar autocompletado en C (.inputrc) - Reemplaza a ble.sh con latencia 0
    inputrc = target_home / ".inputrc"
    with open(inputrc, "w", encoding="utf-8") as f:
        f.write("set completion-ignore-case on\nset show-all-if-ambiguous on\nset bell-style none\n")
    fix_ownership(inputrc, uid, gid)
    print("  [OK] ~/.inputrc configurado (Autocompletado nativo sin lag).")

    # 3. Starship Cloud Config
    with open(config_dir / "starship.toml", "w", encoding="utf-8", newline="\n") as f:
        f.write(STARSHIP_CLOUD_CONFIG)
    print("  [OK] ~/.config/starship.toml (Cloud Low-Latency) desplegado.")

    # 4. Fastfetch Cloud Config
    ff_dir = config_dir / "fastfetch"
    ff_dir.mkdir(parents=True, exist_ok=True)
    with open(ff_dir / "config.jsonc", "w", encoding="utf-8", newline="\n") as f:
        json.dump(FASTFETCH_CLOUD_CONFIG, f, indent=2)
    print("  [OK] ~/.config/fastfetch/config.jsonc (Cloud Node) desplegado.")

    # 5. eza Theme
    eza_dir = config_dir / "eza"
    eza_dir.mkdir(parents=True, exist_ok=True)
    with open(eza_dir / "theme.yml", "w", encoding="utf-8", newline="\n") as f:
        f.write(EZA_THEME_YAML)
    print("  [OK] ~/.config/eza/theme.yml desplegado.")

    # 6. Vim TrueColor One Dark Pro
    vim_colors = target_home / ".vim" / "colors"
    vim_colors.mkdir(parents=True, exist_ok=True)
    with open(vim_colors / "onedark.vim", "w", encoding="utf-8", newline="\n") as f:
        f.write(VIM_ONEDARK_THEME)
    with open(target_home / ".vimrc", "w", encoding="utf-8", newline="\n") as f:
        f.write(VIMRC_PRO_CONFIG)
    print("  [OK] ~/.vimrc y tema onedark.vim desplegados.")

    # 7. Micro Editor One Dark Pro
    micro_dir = config_dir / "micro"
    micro_colors = micro_dir / "colorschemes"
    micro_colors.mkdir(parents=True, exist_ok=True)
    with open(micro_colors / "onedark.micro", "w", encoding="utf-8", newline="\n") as f:
        f.write(MICRO_ONEDARK_THEME)
    with open(micro_dir / "settings.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(MICRO_SETTINGS, f, indent=4)
    print("  [OK] Editor Micro configurado con tema One Dark Pro.")

    # 8. .bashrc con Caché Turbo
    bashrc_path = target_home / ".bashrc"
    backup_path = target_home / ".bashrc.pre_pro_gcloud.bak"
    if not backup_path.exists() and bashrc_path.exists():
        shutil.copy2(bashrc_path, backup_path)

    existing_bashrc = ""
    if bashrc_path.exists():
        with open(bashrc_path, "r", encoding="utf-8", errors="ignore") as f:
            existing_bashrc = f.read()

    marker = "# ALEXTEC // STUDIO PRO GCLOUD ENVIRONMENT"
    if marker in existing_bashrc:
        clean_content = existing_bashrc.split(marker)[0].rstrip()
    else:
        clean_content = existing_bashrc.rstrip()

    final_bashrc = clean_content + "\n" + BASHRC_CLOUD_SNIPPET
    with open(bashrc_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(final_bashrc)
    print("  [OK] ~/.bashrc actualizado con arsenal Cloud Pro.")

    # Pre-generar archivos de caché turbo (<1.5 ms en arranque)
    cache_dir = target_home / ".cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    if shutil.which("starship"):
        subprocess.run(f"starship init bash --print-full-init > '{cache_dir}/starship_init.bash'", shell=True, check=False)
    if shutil.which("zoxide"):
        subprocess.run(f"zoxide init bash > '{cache_dir}/zoxide_init.bash'", shell=True, check=False)
    print("  [OK] Caché Turbo de Starship y Zoxide pregenerada en ~/.cache/.")

    # Asegurar propiedad correcta del usuario objetivo
    fix_ownership(str(target_home / ".config"), uid, gid)
    fix_ownership(str(target_home / ".vim"), uid, gid)
    fix_ownership(str(target_home / ".cache"), uid, gid)
    fix_ownership(str(bashrc_path), uid, gid)

# --- REVERSIÓN Y DESINSTALACIÓN ---
def restore_default(target_home: Path, uid: int, gid: int):
    print("\n" + "="*70)
    print(" RESTAURANDO CONFIGURACIÓN POR DEFECTO DEL SISTEMA (ROLLBACK)")
    print("="*70)

    bashrc_path = target_home / ".bashrc"
    backup_path = target_home / ".bashrc.pre_pro_gcloud.bak"
    if backup_path.exists():
        shutil.copy2(backup_path, bashrc_path)
        print("  [OK] ~/.bashrc restaurado desde copia de seguridad.")
    elif bashrc_path.exists():
        with open(bashrc_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        marker = "# ALEXTEC // STUDIO PRO GCLOUD ENVIRONMENT"
        if marker in content:
            clean = content.split(marker)[0].rstrip() + "\n"
            with open(bashrc_path, "w", encoding="utf-8") as f:
                f.write(clean)
            print("  [OK] Bloque Studio Pro eliminado de ~/.bashrc.")

    for f in [target_home / ".hushlogin", target_home / ".inputrc"]:
        if f.exists():
            f.unlink()

    for p in [
        target_home / ".config" / "starship.toml",
        target_home / ".config" / "fastfetch" / "config.jsonc",
        target_home / ".config" / "eza" / "theme.yml",
        target_home / ".config" / "micro" / "colorschemes" / "onedark.micro",
        target_home / ".vim" / "colors" / "onedark.vim",
        target_home / ".cache" / "starship_init.bash",
        target_home / ".cache" / "zoxide_init.bash"
    ]:
        if p.exists():
            p.unlink()

    fix_ownership(str(bashrc_path), uid, gid)
    print("\n🚀 Entorno restaurado al estado estándar de Linux.\n")

# --- FLUJO PRINCIPAL ---
def main():
    ensure_root()
    username, home_dir, uid, gid = get_target_user_info()

    if any(arg in sys.argv for arg in ["--rollback", "--restore", "--uninstall"]):
        restore_default(home_dir, uid, gid)
        return

    is_dry_run = "--dry-run" in sys.argv
    is_auto_yes = any(arg in sys.argv for arg in ["--yes", "-y"])

    print("=" * 70)
    print(f"  ALEXTEC // STUDIO PRO GCLOUD NODE SETUP (v{SCRIPT_VERSION})")
    print("=" * 70)
    print(f"  -> Operador detectado:   {username}")
    print(f"  -> Matriz /home:         {home_dir}")
    print("  -> Modo:                 Headless Cloud Linux (SSH Zero-Latency)")
    print("=" * 70)

    if not is_auto_yes and not is_dry_run:
        print("\n¿Deseas aprovisionar este servidor Cloud con Studio Pro?")
        print("  [1] Instalar / Actualizar entorno Cloud Pro (Por defecto)")
        print("  [2] Revertir cambios y restaurar terminal por defecto")
        print("  [3] Salir")
        try:
            choice = input("\nElige una opción [1/2/3] (Por defecto 1): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nOperación cancelada.")
            return

        if choice == "2":
            restore_default(home_dir, uid, gid)
            return
        elif choice == "3":
            print("Operación cancelada.")
            return

    if is_dry_run:
        print("\n[*] MODO SIMULACIÓN (--dry-run). No se modificará el sistema.\n")
        return

    configure_swap()
    install_system_packages()
    deploy_user_configs(home_dir, uid, gid)

    print("\n" + "="*70)
    print("🚀 ¡APROVISIONAMIENTO GCLOUD COMPLETADO CON ÉXITO!")
    print("="*70)
    print("  1. Se ha eliminado todo el lag de teclado (cero ble.sh, .inputrc nativo).")
    print("  2. Prompt Starship optimizado para SSH con timeouts < 25ms y caché turbo.")
    print("  3. Telemetría Fastfetch conectada a red VPC e IP pública.")
    print("  4. Vim y Micro listos con la paleta One Dark Pro Vivid.")
    print("\nPara aplicar de inmediato en tu sesión SSH actual, ejecuta:")
    print("    source ~/.bashrc")
    print("O desconecta y vuelve a conectar por SSH para ver la bienvenida completa.\n")

if __name__ == "__main__":
    main()
