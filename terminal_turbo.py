#!/usr/bin/env python3
''''true
# --- UNIVERSAL BASH / PYTHON BOOTSTRAP ---
# Si ejecutas este archivo en Linux con: bash terminal_turbo.py o ./terminal_turbo.py
if command -v python3 >/dev/null 2>&1; then
    exec python3 "$0" "$@"
elif command -v python >/dev/null 2>&1; then
    exec python "$0" "$@"
else
    echo "[*] Python 3 no detectado. Instalando..."
    if command -v apt-get >/dev/null 2>&1; then
        sudo apt-get update -y && sudo apt-get install -y python3
        exec python3 "$0" "$@"
    else
        echo "[!] Error: Se requiere python3. Instalalo con el gestor de paquetes de tu distribucion."
        exit 1
    fi
fi
exit 0
'''
"""
Script todo-en-uno automatizado Cyberpunk Terminal - EDICION TURBO // LINUX-FIRST (ALTO RENDIMIENTO):
  - Opcion 1: Windows Terminal + WSL (Ubuntu)
  - Opcion 2: Linux Nativo (Ubuntu / Debian / derivados)

Mejoras Esteticas V3.1 (sobre V3 Pro):
  - 1. Fondo optimizado (solido #08090F) con GIF animado cyberpunk a 25% opacidad.
  - 2. Cursor neon pulsante (#00ff9f) para contraste optimo en fondo oscuro.
  - 3. Separadores Powerline con Nerd Font en Starship (jobs en background, python virtualenv).
  - 4. Bootloader animado typewriter linea por linea (estilo sci-fi).
  - 5. EZA_COLORS expandido con +40 extensiones clasificadas y paleta 256 colores.
  - 6. Viewport calibrado (initialRows 32) para ajuste pixel-perfect de bootloader y fastfetch.
  - 7. Sonidos y efectos bellStyle (audible + taskbar) en Windows Terminal.
  - 8. Fastfetch con modulo datetime y separador estetico.
  - 9. GRC aliases completos (ping, make, gcc, g++, netstat, diff, dig, mount, ps, tail, head).

Mejoras V3 Pro:
  - Lazygit (TUI interactivo de Git con tema Cyberpunk) y Glow (visor de Markdown).
  - FZF con previsualizacion en vivo (batcat para archivos, eza para carpetas).
  - Superpoderes QoL: fkill (selector interactivo), extract (descompresor universal),
    cheat (chuletas al vuelo), mkcd (crear y entrar), clean-ram (liberar cache WSL).
  - Lanzador 'app' ampliado a mas de 25 herramientas, juegos y protocolos nativos.
  - Ligaduras tipograficas (calt) y contraste adaptativo en Windows Terminal.
  - Fastfetch 2.0 con barras de progreso HUD y Starship multi-lenguaje.
  - Optimizacion ble.sh aislada del disco de Windows para tecleo con latencia cero.

Uso interactivo:
    python terminal_turbo.py          (Windows)
    python3 terminal_turbo.py         (Linux / WSL)
    bash terminal_turbo.py            (Linux / WSL)

Uso no interactivo:
    python terminal_turbo.py --wsl
    python terminal_turbo.py --linux
"""
import configparser
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
import shutil
import tarfile
import base64
import platform

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

IS_WINDOWS = sys.platform == "win32"

if IS_WINDOWS:
    import ctypes
    import winreg

FONTS = {
    # JetBrainsMono Nerd Font (Ligaduras de codigo OpenType calt + Iconos Nerd Fonts)
    "JetBrainsMonoNerdFont-Regular.ttf": "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz",
    "JetBrainsMonoNerdFont-Bold.ttf": "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz",
    "JetBrainsMonoNerdFont-Italic.ttf": "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz",
    "JetBrainsMonoNerdFont-BoldItalic.ttf": "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz",
    # MesloLGS NF (Mantenida como backup para fácil reversión)
    "MesloLGS NF Regular.ttf": "https://github.com/romkatv/powerlevel10k-media/raw/master/MesloLGS%20NF%20Regular.ttf",
    "MesloLGS NF Bold.ttf": "https://github.com/romkatv/powerlevel10k-media/raw/master/MesloLGS%20NF%20Bold.ttf",
    "MesloLGS NF Italic.ttf": "https://github.com/romkatv/powerlevel10k-media/raw/master/MesloLGS%20NF%20Italic.ttf",
    "MesloLGS NF Bold Italic.ttf": "https://github.com/romkatv/powerlevel10k-media/raw/master/MesloLGS%20NF%20Bold%20Italic.ttf",
}

BLERC_CONFIG = """_ble_contrib_fzf_base=/usr/share/doc/fzf/examples
ble-import -d integration/fzf-completion
ble-import -d integration/fzf-key-bindings
bleopt exec_errexit_mark=

# --- OPTIMIZACIONES DE RENDIMIENTO DE TECLADO (LATENCIA CERO // THINKPAD TURBO) ---
# 1. Latencia sincrona 0 ms: la tecla aparece inmediatamente en pantalla sin esperar al resaltador
bleopt highlight_timeout_sync=0

# 2. Desactivar evaluacion de archivos y ls_colors en disco mientras se teclea
bleopt highlight_filename=0
bleopt filename_ls_colors=

# 3. Desactivar sugerencias automaticas en segundo plano (autocompletado puro bajo demanda con <Tab>)
bleopt complete_auto_complete=0
bleopt complete_auto_history=0

# 4. Carga diferida de historial para evitar I/O innecesario
bleopt history_share=0
bleopt history_lazyload=1

# 5. Busqueda de comandos ultrarrapida: consulta SOLO directorios nativos de Linux (0.5 ms vs 70 ms)
# 5. ELIMINAR COMPROBACION PESADA DE COMANDOS:
# Asigna directamente tipo valido en memoria (0.0 ms) sin escanear el disco ni el PATH
function ble/util/type {
  ble/util/assign-array "$1" 'echo file' "$2"
}

# --- PALETA CYBERPUNK PARA RESALTADO DE COMANDOS EN TIEMPO REAL ---
# Comando en curso de escritura en color neutro (se ilumina al confirmarse valido)
ble-face -s syntax_command none
# Comandos validos en verde neon (archivos ejecutables, alias y funciones)
ble-face -s command_file fg=#00ff9f
ble-face -s command_alias fg=#00ff9f
ble-face -s command_function fg=#00ff9f
# Comandos integrados (cd, echo, export, type) en cyan brillante (sin falsos rojos)
ble-face -s command_builtin fg=#00f0ff,bold
# Errores de sintaxis reales en blanco sobre fucsia neon
ble-face -s syntax_error fg=#ffffff,bg=#ff0055
"""

STARSHIP_CONFIG = """scan_timeout = 10
command_timeout = 25

format = \"\"\"
[╭─](bold #ff0055)[](fg:#ff0055)[ 󰕈 ALEXTEC // NET_OS ](bold fg:#050508 bg:#ff0055)[](fg:#ff0055 bg:#1a102f)$directory$git_branch$jobs$cmd_duration$time[](fg:#1a102f)
[╰─](bold #ff0055)[ 󰒋 CYBER_DECK ](bold #00f0ff)[──](bold #ff0055)$status$character\"\"\"

[directory]
truncation_length = 3
truncate_to_repo = false
format = "[ 📁 LOC:$path ](bold fg:#00f0ff bg:#1a102f)"

[git_branch]
symbol = " "
format = "[│ ](fg:#3a2e56 bg:#1a102f)[$symbol$branch ](bold fg:#b026ff bg:#1a102f)"

[git_status]
disabled = true

[docker_context]
disabled = true

[nodejs]
disabled = true

[rust]
disabled = true

[golang]
disabled = true

[c]
disabled = true

[python]
disabled = true

[jobs]
symbol = "⏳ "
threshold = 1
format = "[│ ](fg:#3a2e56 bg:#1a102f)[$symbol$number ](bold fg:#ffe600 bg:#1a102f)"

[cmd_duration]
min_time = 2000
format = "[│ ](fg:#3a2e56 bg:#1a102f)[⏱ $duration ](bold fg:#ffe600 bg:#1a102f)"

[time]
disabled = false
time_format = "%R"
format = "[│ ](fg:#3a2e56 bg:#1a102f)[🕒 $time ](bold fg:#ffe600 bg:#1a102f)"

[status]
disabled = false
format = "[✖ CODE: $status ](bold #ff0055)"

[character]
success_symbol = "[⚡LINK:ACTIVE ❯](bold #00ff9f) "
error_symbol = "[⚠ ERROR:DETECTED ❯](bold #ff0055) "
"""

BASHRC_CONFIG = """# --- CYBERPUNK CONFIG ---
[[ $- == *i* ]] && source ~/.local/share/blesh/ble.sh --noattach

# Historial ampliado y navegacion inteligente (QoL)
export HISTSIZE=50000
export HISTFILESIZE=100000
export HISTCONTROL=ignoreboth:erasedups
export HISTTIMEFORMAT="%F %T "
shopt -s histappend 2>/dev/null || true
shopt -s autocd 2>/dev/null || true
shopt -s cdspell 2>/dev/null || true
shopt -s dirspell 2>/dev/null || true

# Optimizacion de PATH: Priorizar Linux nativo y aislar directorios lentos de Windows
if [[ -n "$PATH" ]]; then
    _clean_path=""
    _old_ifs="$IFS"; IFS=':'
    for _p in $PATH; do
        # Omitir carpetas pesadas de Windows excepto Windows/System32 y VS Code
        if [[ "$_p" == /mnt/c/* ]]; then
            case "$_p" in
                *"/WINDOWS/system32"*|*"/windows/system32"*|*"/System32"*) ;;
                *"/WINDOWS"|*"/Windows"|*"/windows") ;;
                *"/Microsoft VS Code/bin"*|*"/microsoft vs code/bin"*) ;;
                *) continue ;;
            esac
        fi
        case ":$_clean_path:" in
            *:"$_p":*) ;;
            *) _clean_path="${_clean_path:+$_clean_path:}$_p" ;;
        esac
    done
    IFS="$_old_ifs"
    PATH="$_clean_path"
    unset _clean_path _old_ifs _p
fi

# Banner de bienvenida y telemetria (solo en terminal principal, no en subpaneles de tmux)
if [[ -z "$TMUX" ]]; then
    _kver=""
    if [[ -r /proc/sys/kernel/osrelease ]]; then
        read -r _kver < /proc/sys/kernel/osrelease
        _kver="${_kver%%-*}"
    else
        _kver="6.6.87.2"
    fi
    read -r _node_ip _ < <(hostname -I 2>/dev/null || true)
    [[ -z "$_node_ip" ]] && _node_ip="127.0.0.1"

    _boot_lines=(
        "\\e[1;35m┌── [\\e[1;36m ALEXTEC // NEURAL_LINK BOOT V3.1 \\e[1;35m] ──────────────────────────────────\\e[0m"
        "\\e[1;35m├──\\e[0m \\e[1;33m⚡ KERNEL:\\e[0m \\e[1;36m${_kver}-WSL2\\e[0m"
        "\\e[1;35m├──\\e[0m \\e[1;33m⚡ SYSTEMD:\\e[0m \\e[1;32mACTIVE\\e[0m \\e[1;35m//\\e[0m \\e[1;33mICE_FIREWALL:\\e[0m \\e[1;32mARMED\\e[0m"
        "\\e[1;35m├──\\e[0m \\e[1;36m🌐 NET_NODE:\\e[0m \\e[1;32m${_node_ip}\\e[0m \\e[1;35m//\\e[0m \\e[1;31mSECURITY:\\e[0m \\e[1;35mENCRYPTED\\e[0m"
        "\\e[1;35m└──\\e[0m \\e[1;36m⚡ DECK: READY\\e[0m"
    )
    printf "%b\n" "${_boot_lines[@]}"
    unset _kver _node_ip _boot_lines

    # Fastfetch al entrar
    command -v fastfetch >/dev/null 2>&1 && fastfetch

    # Estado Netrunner aleatorio
    CYBER_STATUSES=(
        "\\e[1;36m[⚡ NEURAL_LINK ESTABLISHED // LATENCY: 0.1ms // ALL NODES SECURED]\\e[0m"
        "\\e[1;35m[⚡ ICE BYPASS COMPLETE // PROTOCOL: ARASAKA-V4 DECRYPTED]\\e[0m"
        "\\e[1;36m[⚡ CYBER_DECK OVERCLOCK // CPU: 32-CORE // VRAM BUFFER: OK]\\e[0m"
        "\\e[1;32m[⚡ NETRUNNER ACTIVE // PROXY ROUTED // TRACE AVOIDED]\\e[0m"
        "\\e[1;35m[⚡ SYSTEM DIAGNOSTIC // INTEGRITY: 100% // READY SAMURAI]\\e[0m"
    )
    echo -e "${CYBER_STATUSES[$RANDOM % ${#CYBER_STATUSES[@]}]}\\n"
fi

# Alias inteligentes
alias grep='grep --color=auto'
alias fgrep='fgrep --color=auto'
alias egrep='egrep --color=auto'
alias ls='eza --icons --group-directories-first'
alias ll='eza -la --icons --group-directories-first'
alias llg='eza -la --icons --git --group-directories-first'
alias tree='eza --tree --icons'
if command -v batcat >/dev/null 2>&1; then
    alias cat='batcat'
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat'
fi
export BAT_THEME="Dracula"
alias nano='micro'
export EDITOR="micro"
export VISUAL="micro"

# Manuales man a todo color con batcat
if command -v batcat >/dev/null 2>&1; then
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
elif command -v bat >/dev/null 2>&1; then
    export MANPAGER="sh -c 'col -bx | bat -l man -p'"
fi
export MANROFFOPT="-c"
export EZA_COLORS="di=1;35:ex=1;36:ln=1;33:or=4;31:mi=9;31:\
*.sh=1;36:*.bash=1;36:*.zsh=1;36:\
*.py=1;33:*.js=1;33:*.ts=1;36:*.jsx=1;33:*.tsx=1;36:\
*.rs=38;5;208:*.go=38;5;39:*.c=38;5;75:*.cpp=38;5;75:*.h=38;5;111:\
*.java=38;5;167:*.rb=38;5;196:\
*.json=33:*.toml=33:*.yaml=33:*.yml=33:*.xml=33:*.ini=33:*.cfg=33:*.env=33:\
*.md=1;32:*.txt=37:*.log=90:*.csv=37:\
*.html=38;5;166:*.css=38;5;39:*.scss=38;5;204:\
*.sql=38;5;222:*.db=38;5;222:\
*.zip=1;31:*.tar=1;31:*.gz=1;31:*.xz=1;31:*.bz2=1;31:*.7z=1;31:*.rar=1;31:*.deb=1;31:\
*.png=1;35:*.jpg=1;35:*.jpeg=1;35:*.gif=1;35:*.svg=1;35:*.ico=1;35:*.webp=1;35:\
*.mp4=1;35:*.mkv=1;35:*.avi=1;35:*.mov=1;35:\
*.mp3=38;5;141:*.flac=38;5;141:*.wav=38;5;141:*.ogg=38;5;141:\
*.pdf=38;5;196:*.doc=38;5;39:*.docx=38;5;39:*.xls=38;5;34:*.pptx=38;5;166:\
*.lock=90:*.bak=90:*.tmp=90:*.swp=90"
alias update='sudo apt update && sudo apt upgrade -y'
alias cls='clear'
alias ports='ss -tulpn'
alias myip="ip -br a"
if command -v clip.exe >/dev/null 2>&1; then
    alias copy='clip.exe'
    alias pbcopy='clip.exe'
elif command -v wl-copy >/dev/null 2>&1; then
    alias copy='wl-copy'
    alias pbcopy='wl-copy'
elif command -v xclip >/dev/null 2>&1; then
    alias copy='xclip -selection clipboard'
    alias pbcopy='xclip -selection clipboard'
fi

# Herramientas Pro V3
alias lzd='lazydocker'
alias lg='lazygit'
alias md='glow'
if command -v fdfind >/dev/null 2>&1 && ! command -v fd >/dev/null 2>&1; then
    alias fd='fdfind'
fi
alias matrix='cmatrix -b -C cyan -u 7 || true'
alias matrix-pink='cmatrix -b -C red -u 7 || true'
alias netrunner='cmatrix -b -C magenta -u 7 || true'
alias clock='tty-clock -c -C 6 -B -s -b || true'
alias clock-pink='tty-clock -c -C 1 -B -s -b || true'
alias clock-purple='tty-clock -c -C 5 -B -s -b || true'

# Atajos de navegacion rapida
alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
alias mnt='cd /mnt'

# Atajos de Git enriquecidos
alias gst='git status -sb'
alias gdiff='git diff'
alias glog='git log --oneline --decorate --graph -n 15'

# --- SUPERPODERES Y FUNCIONES QoL V3 ---

# Liberar memoria cache retenida por WSL y devolverla a Windows
clean-ram() {
    echo -e "\\e[1;36m[⚡] Liberando memoria cache en WSL...\\e[0m"
    sudo sync
    echo 3 | sudo tee /proc/sys/vm/drop_caches >/dev/null
    echo -e "\\e[1;32m[OK] Memoria cache liberada y devuelta a Windows.\\e[0m"
}

# Crear carpeta y entrar inmediatamente
mkcd() {
    if [ -z "$1" ]; then
        echo "Uso: mkcd <directorio>"
        return 1
    fi
    mkdir -p "$1" && cd "$1"
}

# Descompresor universal inteligente
extract() {
    if [ -z "$1" ]; then
        echo "Uso: extract <archivo>"
        return 1
    fi
    if [ ! -f "$1" ]; then
        echo "extract: '$1' no es un archivo valido"
        return 1
    fi
    case "$1" in
        *.tar.bz2)   tar xjf "$1"     ;;
        *.tar.gz)    tar xzf "$1"     ;;
        *.tar.xz)    tar xJf "$1"     ;;
        *.tar.zst)   tar --zstd -xf "$1" ;;
        *.bz2)       bunzip2 "$1"     ;;
        *.rar)       unrar x "$1"     ;;
        *.gz)        gunzip "$1"      ;;
        *.tar)       tar xf "$1"      ;;
        *.tbz2)      tar xjf "$1"     ;;
        *.tgz)       tar xzf "$1"     ;;
        *.zip)       unzip "$1"       ;;
        *.Z)         uncompress "$1"  ;;
        *.7z)        7z x "$1"        ;;
        *.xz)        unxz "$1"        ;;
        *.zst)       unzstd "$1"      ;;
        *)           echo "extract: formato '$1' no soportado" ; return 1 ;;
    esac
}

# Chuletas rapidas de comandos sin abrir navegador (con fallback offline resiliente)
cheat() {
    if [ -z "$1" ]; then
        echo "Uso: cheat <comando>"
        echo "Ejemplos: cheat tar, cheat curl, cheat git, cheat docker"
        return 0
    fi
    local res
    if res=$(curl -sf -m 4 "cheat.sh/$1?T" 2>/dev/null) && [ -n "$res" ]; then
        if command -v batcat >/dev/null 2>&1; then
            echo "$res" | batcat -p -l bash 2>/dev/null
        elif command -v bat >/dev/null 2>&1; then
            echo "$res" | bat -p -l bash 2>/dev/null
        else
            echo "$res"
        fi
    elif command -v tldr >/dev/null 2>&1; then
        tldr "$1"
    else
        echo -e "\\e[1;31m[!] No se pudo obtener la ayuda de '$1' (cheat.sh caido y tldr no disponible).\\e[0m"
        return 1
    fi
}

# Matador de procesos interactivo con FZF
fkill() {
    local pids
    pids=$(ps -ef | sed 1d | fzf -m \\
        --header="[ENTER] Cerrar proceso(s) | [TAB] Seleccion multiple | [ESC] Cancelar" \\
        --prompt="⚡ Cerrar Proceso ❯ " \\
        --color="bg+:#1a102f,bg:#0d0a1a,spinner:#00ff9f,hl:#ff0055,fg:#e0f7fa,header:#00f0ff,info:#ffe600,pointer:#00ff9f,marker:#00ff9f,fg+:#ffffff,prompt:#00f0ff,hl+:#ff0055" | awk '{print $2}')
    if [ -n "$pids" ]; then
        echo "$pids" | xargs -r kill -${1:-15}
        echo -e "\\e[1;32m⚡ Proceso(s) finalizado(s) correctamente.\\e[0m"
    else
        echo "Operacion cancelada. Ningun proceso afectado."
    fi
}

# Consulta rapida del clima
weather() {
    local loc="${1:-}"
    local cols=$(tput cols 2>/dev/null || echo 128)
    local q="m1FQ"
    [ "$cols" -lt 126 ] && q="m1nFQ"
    [ "$cols" -lt 65 ] && q="0mQ"

    curl -s -m 4 "wttr.in/${loc}?${q}" 2>/dev/null | sed -E \
        -e 's/([─┌┐└┘├┤┬┴┼│]+)/\\x1b[1;35m\\1\\x1b[0m/g' \
        -e 's/\\b(Morning|Noon|Evening|Night)\\b/\\x1b[1;36m\\1\\x1b[0m/g' \
        -e 's/\\b([A-Z][a-z]{2} [0-9]{1,2} [A-Z][a-z]{2})\\b/\\x1b[1;31m\\1\\x1b[0m/g' \
        -e 's/\\b(Sunny|Clear|Partly cloudy|Cloudy|Overcast|Patchy rain|Light rain|Moderate rain|Heavy rain|Fog|Mist)\\b/\\x1b[1;36m\\1\\x1b[0m/g' || curl -s -m 4 "wttr.in/${loc}?0Q"
}

# Abrir archivos, carpetas o URLs con su aplicacion predeterminada
open() {
    if [ $# -eq 0 ]; then
        if command -v cmd.exe >/dev/null 2>&1; then
            cmd.exe /c start "" . 2>/dev/null || true
        elif command -v explorer.exe >/dev/null 2>&1; then
            explorer.exe . 2>/dev/null || true
        elif command -v xdg-open >/dev/null 2>&1; then
            xdg-open . >/dev/null 2>&1 &
        fi
        return 0
    fi

    for target in "$@"; do
        if [[ "$target" =~ ^https?:// ]]; then
            if command -v cmd.exe >/dev/null 2>&1; then
                cmd.exe /c start "" "$target" 2>/dev/null || true
            elif command -v xdg-open >/dev/null 2>&1; then
                xdg-open "$target" >/dev/null 2>&1 &
            fi
        elif [ -e "$target" ]; then
            local win_path
            win_path=$(wslpath -w "$(realpath "$target")" 2>/dev/null || echo "$target")
            if command -v cmd.exe >/dev/null 2>&1; then
                cmd.exe /c start "" "$win_path" 2>/dev/null || true
            elif command -v explorer.exe >/dev/null 2>&1; then
                explorer.exe "$win_path" 2>/dev/null || true
            elif command -v xdg-open >/dev/null 2>&1; then
                xdg-open "$target" >/dev/null 2>&1 &
            else
                echo "open: no se encontro un gestor para abrir: $target"
                return 1
            fi
        else
            echo "open: archivo o carpeta no encontrado: $target"
            return 1
        fi
    done
    return 0
}

# Lanzador universal de aplicaciones V3 Pro (Windows & Linux)
app() {
    if [ $# -eq 0 ]; then
        echo -e "\\e[1;35m┌── [\\e[1;36m ALEXTEC // UNIVERSAL APP LAUNCHER V3 \\e[1;35m] ───────────────────────────\\e[0m"
        echo -e "\\e[1;33m💻 Desarrollo:   \\e[0m\\e[1;36mcode\\e[0m, \\e[1;36mvscode\\e[0m, \\e[1;36mterminal\\e[0m, \\e[1;36mgithub\\e[0m, \\e[1;36mobsidian\\e[0m, \\e[1;36mnotion\\e[0m"
        echo -e "\\e[1;33m🌐 Navegadores:  \\e[0m\\e[1;36mchrome\\e[0m, \\e[1;36mbrave\\e[0m, \\e[1;36mfirefox\\e[0m, \\e[1;36medge\\e[0m, \\e[1;36mopera\\e[0m"
        echo -e "\\e[1;33m💬 Comunicacion: \\e[0m\\e[1;36mdiscord\\e[0m, \\e[1;36mspotify\\e[0m, \\e[1;36mtelegram\\e[0m, \\e[1;36mwhatsapp\\e[0m, \\e[1;36mslack\\e[0m"
        echo -e "\\e[1;33m🎮 Gaming:       \\e[0m\\e[1;36msteam\\e[0m, \\e[1;36mepic\\e[0m, \\e[1;36mvalorant\\e[0m, \\e[1;36mriot\\e[0m"
        echo -e "\\e[1;33m⚙  Sistema:      \\e[0m\\e[1;36mtaskmgr\\e[0m, \\e[1;36mconfig\\e[0m, \\e[1;36mcalc\\e[0m, \\e[1;36mnotepad\\e[0m, \\e[1;36mpaint\\e[0m, \\e[1;36mexplorer\\e[0m"
        echo -e "\\e[1;35m└── Uso: app <nombre_app> [argumentos / rutas / urls]\\e[0m"
        return 0
    fi

    local target="$1"
    shift

    case "$target" in
        operagx|opera-gx) target="opera" ;;
        word)             target="winword" ;;
        powerpoint|ppt)   target="powerpnt" ;;
        excel)            target="excel" ;;
        bloc|notas)       target="notepad" ;;
        calculadora)      target="calc" ;;
        edge)             target="msedge" ;;
        admin|taskmgr)    target="taskmgr" ;;
        config|settings)  target="ms-settings:" ;;
        control)          target="control" ;;
        spotify)
            if [ $# -gt 0 ]; then
                cmd.exe /c start "" "spotify:search:$*" 2>/dev/null || true
            else
                cmd.exe /c start "" "spotify:" 2>/dev/null || true
            fi
            return 0
            ;;
        discord)
            cmd.exe /c start "" "discord:" 2>/dev/null || cmd.exe /c start "" "discord" 2>/dev/null || true
            return 0
            ;;
        steam)
            cmd.exe /c start "" "steam:" 2>/dev/null || cmd.exe /c start "" "steam" 2>/dev/null || true
            return 0
            ;;
        epic)
            cmd.exe /c start "" "com.epicgames.launcher:" 2>/dev/null || cmd.exe /c start "" "EpicGamesLauncher" 2>/dev/null || true
            return 0
            ;;
        valorant|val)
            if [ -f "/mnt/c/ProgramData/Microsoft/Windows/Start Menu/Programs/Riot Games/VALORANT.lnk" ]; then
                cmd.exe /c start "" "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Riot Games\\VALORANT.lnk" 2>/dev/null || true
            elif [ -f "/mnt/c/Riot Games/Riot Client/RiotClientServices.exe" ]; then
                cmd.exe /c start "" "C:\\Riot Games\\Riot Client\\RiotClientServices.exe" --launch-product=valorant --launch-patchline=live 2>/dev/null || true
            else
                cmd.exe /c start "" "valorant" 2>/dev/null || true
            fi
            return 0
            ;;
        code|vscode)
            if command -v code >/dev/null 2>&1; then
                code "$@"
                return 0
            fi
            local arg_list=()
            for a in "$@"; do
                if [ -e "$a" ]; then
                    arg_list+=("$(wslpath -w "$(realpath "$a")" 2>/dev/null || echo "$a")")
                else
                    arg_list+=("$a")
                fi
            done
            if command -v cmd.exe >/dev/null 2>&1; then
                cmd.exe /c start "" "code" "${arg_list[@]}" 2>/dev/null || true
                return 0
            fi
            ;;
    esac

    if command -v cmd.exe >/dev/null 2>&1; then
        cmd.exe /c start "" "$target" "$@" 2>/dev/null || true
    elif command -v "$target" >/dev/null 2>&1; then
        "$target" "$@" >/dev/null 2>&1 &
    else
        echo "app: aplicacion no encontrada: $target"
        return 1
    fi
    return 0
}

# GRC (Generic Colouriser)
# (grc.sh se omite en login para maxima velocidad; alias directos abajo)
if command -v grc >/dev/null 2>&1; then
    alias ping='grc ping'
    alias traceroute='grc traceroute'
    alias make='grc make'
    alias gcc='grc gcc'
    alias g++='grc g++'
    alias netstat='grc netstat'
    alias diff='grc diff'
    alias dig='grc dig'
    alias mount='grc mount'
    alias ps='grc ps'
    alias tail='grc tail'
    alias head='grc head'
fi

# Zoxide y Starship (Auto-cache: 1.5ms en vez de 47ms)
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

# FZF Cyberpunk Theme & Keybindings Supercargados V3
export FZF_DEFAULT_OPTS="--height 50% --layout=reverse --border --color=bg+:#1a102f,bg:#0d0a1a,spinner:#00ff9f,hl:#ff0055,fg:#e0f7fa,header:#00f0ff,info:#ffe600,pointer:#00ff9f,marker:#00ff9f,fg+:#ffffff,prompt:#00f0ff,hl+:#ff0055"
_fd_cmd=""
if command -v fdfind >/dev/null 2>&1; then
    _fd_cmd="fdfind"
elif command -v fd >/dev/null 2>&1; then
    _fd_cmd="fd"
fi
if [ -n "$_fd_cmd" ]; then
    _fzf_excludes="--exclude .git --exclude node_modules --exclude AppData --exclude 'Datos de programa' --exclude .cache"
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

# Atajos rapidos hacia Windows (manteniendo $HOME en ext4 para maximo rendimiento Linux)
_winhome() {
    local _u
    _u=$(cmd.exe /c "echo %USERNAME%" 2>/dev/null | tr -d '\\r')
    if [ -n "$_u" ] && [ -d "/mnt/c/Users/$_u" ]; then echo "/mnt/c/Users/$_u"; else echo "/mnt/c"; fi
}
cdw() { cd "$(_winhome)" 2>/dev/null || cd /mnt/c; }
cdd() { cd "$(_winhome)/Downloads" 2>/dev/null || true; }
cdp() { cd "$(_winhome)/Documents/GitHub" 2>/dev/null || true; }
alias opgx='cmd.exe /c start "" "opera" 2>/dev/null || true'

[[ ${BLE_VERSION-} ]] && ble-attach || true
"""

FASTFETCH_ASCII = """$1                    ▄              ▄
$1                   ███            ███
$1                  ██ ██   ▄▄▄▄   ██ ██
$1              ▄▄███   ██ ██████ ██   ███▄▄
$1             ███  ▀    ▀████████▀    ▀  ███
$1           ███    ▄▄▄              ▄▄▄    ███
$1           ███   █████    ████    █████   ███
$1           ███   ███▀██  ██████  ██▀███   ███
$1            ███▄  ▀███▀  ██████  ▀███▀  ▄███
$1             ▀████▄     ████████     ▄████▀
$1                 ▀████████████████████▀
$1                   ██  ██  ██  ██  ██
$1                    ▀   ▀   ▀   ▀   ▀

$2█████╗ ██╗     ███████╗██╗  ██╗████████╗███████╗ ██████╗
$2██╔══██╗██║     ██╔════╝╚██╗██╔╝╚══██╔══╝██╔════╝██╔════╝
$2███████║██║     █████╗   ╚███╔╝    ██║   █████╗  ██║     
$2██╔══██║██║     ██╔══╝   ██╔██╗    ██║   ██╔══╝  ██║     
$2██║  ██║███████╗███████╗██╔╝ ██╗   ██║   ███████╗╚██████╗
$2╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝ ╚═════╝
"""

FASTFETCH_CONFIG = """{
  "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/master/doc/json_schema.json",
  "logo": {
    "type": "file",
    "source": "~/.config/fastfetch/alextec_oni.txt",
    "color": {
      "1": "red",
      "2": "cyan",
      "3": "yellow"
    },
    "padding": {
      "top": 1,
      "left": 1,
      "right": 3
    }
  },
  "display": {
    "separator": " ❯ ",
    "color": {
      "separator": "cyan",
      "keys": "red",
      "title": "cyan"
    },
    "percent": {
      "type": 3
    },
    "bar": {
      "char": {
        "elapsed": "■",
        "total": "□"
      },
      "width": 12
    }
  },
  "modules": [
    {
      "type": "title",
      "color": {
        "user": "cyan",
        "at": "red",
        "host": "cyan"
      }
    },
    {
      "type": "separator",
      "string": "─"
    },
    {
      "type": "os",
      "key": "󰕈 OS",
      "keyColor": "red"
    },
    {
      "type": "host",
      "key": "󰒋 Host",
      "keyColor": "red"
    },
    {
      "type": "kernel",
      "key": "󰌽 Kernel",
      "keyColor": "red"
    },
    {
      "type": "uptime",
      "key": "󰅐 Uptime",
      "keyColor": "red"
    },
    {
      "type": "shell",
      "key": "󰞌 Shell",
      "keyColor": "red"
    },
    {
      "type": "terminal",
      "key": "󰞍 Terminal",
      "keyColor": "red"
    },
    {
      "type": "cpu",
      "key": "󰻠 CPU",
      "keyColor": "red",
      "showPeCoreCount": true
    },
    {
      "type": "gpu",
      "key": "󰢮 GPU",
      "keyColor": "red"
    },
    {
      "type": "memory",
      "key": "󰍛 Memory",
      "keyColor": "red"
    },
    {
      "type": "swap",
      "key": "󰓡 Swap",
      "keyColor": "red"
    },
    {
      "type": "disk",
      "key": "󰋊 Disk (/)",
      "folders": "/",
      "keyColor": "red"
    },
    {
      "type": "localip",
      "key": "󰩟 Local IP",
      "keyColor": "red"
    },
    {
      "type": "separator",
      "string": "━"
    },
    {
      "type": "datetime",
      "key": "󰃰 Date",
      "keyColor": "red",
      "format": {
        "type": 13
      }
    },
    "break",
    {
      "type": "colors",
      "symbol": "circle"
    }
  ]
}
"""

TMUX_CONFIG = """# ==========================================
# ALEXTEC // NET_OS - TMUX CYBERPUNK CONFIG
# ==========================================

# Soporte completo de 256 colores y TrueColor
set -g default-terminal "xterm-256color"
set -as terminal-overrides ",xterm-256color:Tc"

# Habilitar soporte completo para raton (clic, seleccion, redimensionar paneles, scroll)
set -g mouse on

# Indices de ventana y panel base 1 (mas ergonomico)
set -g base-index 1
setw -g pane-base-index 1
set -g renumber-windows on

# Division intuitiva de paneles (conserva directorio actual)
bind | split-window -h -c "#{pane_current_path}"
bind \\\\ split-window -h -c "#{pane_current_path}"
bind - split-window -v -c "#{pane_current_path}"
bind _ split-window -v -c "#{pane_current_path}"
unbind '"'
unbind %

# Navegacion rapida entre paneles con Alt + Flechas (sin prefijo)
bind -n M-Left select-pane -L
bind -n M-Right select-pane -R
bind -n M-Up select-pane -U
bind -n M-Down select-pane -D

# Recargar configuracion con r
bind r source-file ~/.tmux.conf \\; display-message " ⚡ TMUX // CONFIG_RELOADED "

# Historial amplio
set -g history-limit 15000

# Reducir delay de escape para maxima velocidad
set -s escape-time 0

# --- ESTETICA CYBERPUNK HUD ---
set -g status-position bottom
set -g status-justify left
set -g status-style "bg=#0d0a1a,fg=#e0f7fa"

# Bordes de paneles
set -g pane-border-style "fg=#1f1838"
set -g pane-active-border-style "fg=#00f0ff"

# Lado izquierdo de la barra de estado
set -g status-left-length 50
set -g status-left "#[fg=#050508,bg=#ff0055,bold] 󰕈 ALEXTEC #[fg=#ff0055,bg=#1a102f,nobold]#[fg=#00f0ff,bg=#1a102f,bold] #S #[fg=#1a102f,bg=#0d0a1a,nobold] "

# Ventanas (pestanas)
setw -g window-status-separator " "
setw -g window-status-format "#[fg=#607090,bg=#1a102f] #I  #W #[fg=#1a102f,bg=#0d0a1a]"
setw -g window-status-current-format "#[fg=#050508,bg=#00f0ff,bold] #I  #W #[fg=#00f0ff,bg=#0d0a1a,nobold]"

# Lado derecho de la barra de estado
set -g status-right-length 80
set -g status-right "#[fg=#b026ff,bg=#0d0a1a]#[fg=#ffffff,bg=#b026ff,bold] ⚡ ICE:SECURE #[fg=#ffe600,bg=#b026ff]#[fg=#050508,bg=#ffe600,bold] 🕒 %H:%M #[fg=#ffe600,bg=#0d0a1a]"
"""

MICRO_CONFIG = """{
    "colorscheme": "cyberpunk",
    "softwrap": true,
    "tabsize": 4,
    "autoindent": true,
    "mouse": true,
    "scrollbar": true
}
"""

MICRO_THEME = """color-link default "#E6F7FF,#08090F"
color-link comment "#607090"
color-link identifier "#00F0FF"
color-link constant "#FFE600"
color-link constant.string "#00FF9F"
color-link constant.number "#FFE600"
color-link statement "#FF0055"
color-link symbol "#B537F2"
color-link preproc "#FF3377"
color-link type "#00E5FF"
color-link special "#FFE600"
color-link underlined "underline"
color-link error "bold #FFFFFF,#FF0055"
color-link todo "bold #050508,#FFE600"
color-link statusline "#E6F7FF,#1a102f"
color-link tabbar "#607090,#0d0a1a"
color-link indent-char "#1f1838"
color-link line-number "#2E3556"
color-link current-line-number "#00F0FF"
color-link cursor-line "#16192B"
color-link color-column "#16192B"
"""

LAZYGIT_CONFIG = """gui:
  theme:
    activeBorderColor:
      - '#00f0ff'
      - bold
    inactiveBorderColor:
      - '#1a102f'
    selectedLineBgColor:
      - '#1a102f'
    optionsTextColor:
      - '#00ff9f'
    cherryPickedCommitBgColor:
      - '#b026ff'
    cherryPickedCommitFgColor:
      - '#ffffff'
"""


def parse_jsonc(text):
    pattern = r'("(?:\\.|[^"\\])*")|//[^\r\n]*|/\*[\s\S]*?\*/'
    def replace_comments(match):
        if match.group(1):
            return match.group(1)
        return ""
    clean = re.sub(pattern, replace_comments, text)
    clean = re.sub(r',(\s*[}\]])', r'\1', clean)
    return json.loads(clean)


def install_fonts_windows():
    print("\n=== [1/4] Comprobando fuentes JetBrainsMono NF en Windows ===", flush=True)
    fonts_dir = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts")
    os.makedirs(fonts_dir, exist_ok=True)

    jbm_fonts = [
        "JetBrainsMonoNerdFont-Regular.ttf",
        "JetBrainsMonoNerdFont-Bold.ttf",
        "JetBrainsMonoNerdFont-Italic.ttf",
        "JetBrainsMonoNerdFont-BoldItalic.ttf",
    ]
    all_fonts_present = all(os.path.exists(os.path.join(fonts_dir, f)) for f in jbm_fonts)
    if all_fonts_present:
        print("  [OK] Las fuentes JetBrainsMono NF ya estan instaladas. Omitiendo descarga.", flush=True)
        return

    reg_key = winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows NT\CurrentVersion\Fonts",
        0,
        winreg.KEY_SET_VALUE
    )

    archive_url = "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz"
    tmp_archive = os.path.join(tempfile.gettempdir(), "jbm_setup.tar.xz")
    try:
        print("  -> Descargando JetBrainsMono.tar.xz...", flush=True)
        req = urllib.request.Request(archive_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp, open(tmp_archive, "wb") as out_f:
            shutil.copyfileobj(resp, out_f)
        with tarfile.open(tmp_archive, "r:xz") as tar:
            for member in tar.getmembers():
                if member.name in jbm_fonts:
                    dest_path = os.path.join(fonts_dir, member.name)
                    with tar.extractfile(member) as src, open(dest_path, "wb") as dst:
                        dst.write(src.read())
                    win_reg_name = member.name.replace(".ttf", " (TrueType)")
                    winreg.SetValueEx(reg_key, win_reg_name, 0, winreg.REG_SZ, dest_path)
                    try:
                        ctypes.windll.gdi32.AddFontResourceW(dest_path)
                    except Exception:
                        pass
    except Exception as e:
        print(f"     [!] Error descargando/instalando fuentes: {e}", flush=True)
        return
    finally:
        winreg.CloseKey(reg_key)
        if os.path.exists(tmp_archive):
            try: os.remove(tmp_archive)
            except Exception: pass
    try:
        HWND_BROADCAST = 0xFFFF
        WM_FONTCHANGE = 0x001D
        SMTO_ABORTIFHUNG = 0x0002
        result = ctypes.c_ulong()
        ctypes.windll.user32.SendMessageTimeoutW(
            HWND_BROADCAST, WM_FONTCHANGE, 0, 0, SMTO_ABORTIFHUNG, 500, ctypes.byref(result)
        )
    except Exception:
        pass
    print("  [OK] Fuentes instaladas y registradas correctamente.", flush=True)


def configure_windows_terminal(distro="Ubuntu"):
    print("\n=== [2/4] Configurando Windows Terminal (V3.1 Turbo (Linux-First)) ===", flush=True)
    wt_paths = [
        os.path.expandvars(r"%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json"),
        os.path.expandvars(r"%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminalPreview_8wekyb3d8bbwe\LocalState\settings.json"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows Terminal\settings.json"),
    ]
    wt_file = next((p for p in wt_paths if os.path.exists(p)), None)

    if wt_file:
        try:
            with open(wt_file, "r", encoding="utf-8-sig") as f:
                raw_content = f.read()
            try:
                data = json.loads(raw_content)
            except Exception:
                data = parse_jsonc(raw_content)

            cyberpunk_scheme = {
                "name": "Cyberpunk Netrunner",
                "background": "#08090F",
                "foreground": "#E6F7FF",
                "black": "#16192B",
                "red": "#FF0055",
                "green": "#00FF9F",
                "yellow": "#FFE600",
                "blue": "#00F0FF",
                "purple": "#B537F2",
                "cyan": "#00E5FF",
                "white": "#FFFFFF",
                "brightBlack": "#2E3556",
                "brightRed": "#FF3377",
                "brightGreen": "#33FFB2",
                "brightYellow": "#FFEA33",
                "brightBlue": "#33F3FF",
                "brightPurple": "#C45EF5",
                "brightCyan": "#33EAFF",
                "brightWhite": "#FFFFFF",
                "cursorColor": "#FFFFFF",
                "selectionBackground": "#FF0055",
            }
            schemes = [s for s in data.get("schemes", []) if s.get("name") != "Cyberpunk Netrunner"]
            schemes.append(cyberpunk_scheme)
            data["schemes"] = schemes

            data["initialCols"] = 128
            data["initialRows"] = 32

            if isinstance(data.get("profiles"), list):
                profiles_dict = {"list": data["profiles"], "defaults": {}}
                data["profiles"] = profiles_dict
            else:
                profiles_dict = data.setdefault("profiles", {})
            defaults = profiles_dict.setdefault("defaults", {})
            defaults["colorScheme"] = "Cyberpunk Netrunner"
            # Ligaduras activadas (calt) y contraste adaptativo con JetBrainsMono NF
            defaults["font"] = {"face": "JetBrainsMono NF", "size": 11.0, "features": {"calt": 1}}
            defaults["adjustIndistinguishableColors"] = "always"
            defaults["cursorShape"] = "filledBox"
            defaults["cursorColor"] = "#00ff9f"
            defaults["opacity"] = 100
            defaults["useAcrylic"] = False

            # Desplegar imagen de fondo portable desde assets/ si existe
            script_dir = os.path.dirname(os.path.abspath(__file__))
            repo_gif = os.path.join(script_dir, "assets", "lofi_city_skyline.gif")
            dest_gif = os.path.join(os.path.dirname(wt_file), "lofi_city_skyline.gif")
            if os.path.exists(repo_gif):
                try:
                    shutil.copy2(repo_gif, dest_gif)
                    print("  [OK] Imagen de fondo lofi_city_skyline.gif desplegada en Windows Terminal.", flush=True)
                except Exception as e:
                    print(f"  [!] No se pudo copiar GIF de fondo: {e}", flush=True)

            # Escribir icono de pestana Oni en LocalState
            icon_path = os.path.join(os.path.dirname(wt_file), "oni_icon.png")
            oni_b64 = "iVBORw0KGgoAAAANSUhEUgAAAEgAAABICAYAAABV7bNHAAABU0lEQVR4nO2bWw4CIQxFqXGLrtJF1pjML7k8WmAm5yT+OEKx3GlLHUsBAAAAAACA2+Pl4//XU+y+oid8GhY1kVd2z8o3zMYOuyhIgIMEOEhg0THArnu/9n4Uq+yiIMG7bMZF7ZKdBRUoSGDZdYc3xgpFb4yJqo9Q0GwM8g3nqkx6sxwKElS913oP+/U5tRPRSmy1V1tv63woKLsOssasMJq9Zu3NgoIEtrufsxv1vVFQdgzyQ5SXtQ4UlKUgF9koqj6aHd+6jhooSICDBDhod0fRO89E0eNnQUGrHWTlazuq7yy7KEhg0T3nGrMxZHT8bM8aBUVlMa9kE9XnyYpHo3Z7lYuConvSswpZ1VHstUdPehC5Gx6spFUKilo3MUgwnGH8Zr+40g+6yxNmp0FP+q7PSZs4O62+PgpZTICDBDjotH/d+ObrvaAgAAAAAAAAKKfxA0v/x/F/113TAAAAAElFTkSuQmCC"
            try:
                with open(icon_path, "wb") as icf:
                    icf.write(base64.b64decode(oni_b64))
            except Exception:
                pass

            profiles_list = data.get("profiles", {}).get("list", [])
            default_set = False
            for p in profiles_list:
                p_name = p.get("name", "").lower()
                if "ubuntu" in p_name:
                    p["tabTitle"] = "⚡ ALEXTEC // NET_OS"
                    p["suppressApplicationTitle"] = True
                    p["cursorColor"] = "#00ff9f"
                    p["cursorShape"] = "filledBox"
                    p["icon"] = "ms-appdata:///local/oni_icon.png"
                    p["bellStyle"] = ["audible", "taskbar"]
                    p["opacity"] = 100
                    p["useAcrylic"] = False
                    p["startingDirectory"] = f"//wsl.localhost/{distro}/mnt"
                    if os.path.exists(dest_gif):
                        p["backgroundImage"] = dest_gif.replace("\\", "/")
                        p["backgroundImageOpacity"] = 0.25
                        p["backgroundImageAlignment"] = "bottomRight"
                        p["backgroundImageStretchMode"] = "uniformToFill" 
                    if "experimental.pixelShaderPath" in p:
                        del p["experimental.pixelShaderPath"]
                    if "guid" in p and (not default_set or p.get("name", "").lower() == distro.lower()):
                        default_set = True
                        data["defaultProfile"] = p["guid"]
                        print(f"  [OK] Perfil predeterminado establecido a Ubuntu ({p['guid']}).", flush=True)
                elif "powershell" in p_name and "developer" not in p_name:
                    p["backgroundImage"] = None
                    p["cursorShape"] = "bar"
                    p["opacity"] = 100
                    p["useAcrylic"] = False

            bak_path = wt_file + ".bak_pre_cyberpunk"
            if not os.path.exists(bak_path):
                shutil.copy2(wt_file, bak_path)
            new_content = json.dumps(data, indent=4)
            with open(wt_file, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"  [OK] Windows Terminal actualizado con soporte V3.1 ({wt_file}).", flush=True)
        except Exception as e:
            print(f"  [!] Error configurando Windows Terminal: {e}", flush=True)
    else:
        print("  [!] Aviso: No se encontro el archivo settings.json de Windows Terminal.", flush=True)


def configure_wslconfig():
    wslconfig_path = os.path.expandvars(r"%USERPROFILE%\.wslconfig")
    try:
        total_ram_gb = 16
        try:
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]
            stat = MEMORYSTATUSEX()
            stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
                total_ram_gb = round(stat.ullTotalPhys / (1024**3))
        except Exception:
            pass

        # Regla del 25%: Asignar un cuarto de la RAM a WSL (min 2 GB, max 16 GB)
        wsl_ram_gb = max(2, min(16, total_ram_gb // 4))

        is_win11_modern = False
        try:
            ver = platform.version().split(".")
            if len(ver) >= 3 and int(ver[2]) >= 22621:
                is_win11_modern = True
        except Exception:
            pass

        config = configparser.RawConfigParser()
        config.optionxform = str
        if os.path.exists(wslconfig_path):
            with open(wslconfig_path, "rb") as wc_f:
                raw_wc = wc_f.read()
            encodings = ("utf-16",) if b"\x00" in raw_wc else ("utf-8-sig",)
            parsed_ok = False
            for enc in encodings:
                try:
                    tmp_cfg = configparser.RawConfigParser()
                    tmp_cfg.optionxform = str
                    tmp_cfg.read_string(raw_wc.decode(enc))
                    config = tmp_cfg
                    parsed_ok = True
                    break
                except Exception:
                    continue
            if not parsed_ok:
                print("  [!] Aviso: .wslconfig existente ilegible; se deja sin modificar.", flush=True)
                return
            bak_wc = wslconfig_path + ".bak_pre_cyberpunk"
            if not os.path.exists(bak_wc):
                shutil.copy2(wslconfig_path, bak_wc)

        if not config.has_section("wsl2"):
            config.add_section("wsl2")
        def set_default(section, key, value):
            # Solo escribe la clave si el usuario no la ha definido ya
            if not config.has_section(section):
                config.add_section(section)
            if not config.has_option(section, key):
                config.set(section, key, value)

        set_default("wsl2", "memory", f"{wsl_ram_gb}GB")
        set_default("wsl2", "swap", "2GB")

        if is_win11_modern:
            set_default("wsl2", "networkingMode", "nat")
            set_default("wsl2", "dnsTunneling", "false")
            set_default("wsl2", "autoProxy", "true")
            set_default("experimental", "sparseVhd", "true")
            set_default("experimental", "autoMemoryReclaim", "dropcache")
            # dnsTunneling/autoProxy pertenecen a [wsl2]; limpiar copias mal ubicadas de versiones anteriores
            for bad_key in ("dnsTunneling", "autoProxy"):
                if config.has_section("experimental"):
                    config.remove_option("experimental", bad_key)

        with open(wslconfig_path, "w", encoding="utf-8") as f:
            config.write(f, space_around_delimiters=False)
        print(f"  [OK] .wslconfig adaptativo ({config.get('wsl2', 'memory')} de RAM para WSL; se respetan los valores que ya tuvieras).", flush=True)
    except Exception as e:
        print(f"  [!] Aviso: No se pudo configurar .wslconfig: {e}", flush=True)


def setup_wsl(skip_windows=False):
    print("\n=== Comprobando requisitos previos de WSL ===", flush=True)
    try:
        res = subprocess.run(["wsl", "-l", "-q"], capture_output=True, timeout=10)
        raw = res.stdout
        decoded = raw.decode("utf-16le", errors="ignore") if b"\x00" in raw else raw.decode("utf-8", errors="ignore")
        distros = [d.strip() for d in decoded.splitlines() if d.strip()]
        ubuntu_distro = next((d for d in distros if "ubuntu" in d.lower()), None)
        if not ubuntu_distro:
            print("  [!] ERROR: No se detecto ninguna distribucion de Ubuntu en WSL.", flush=True)
            print("      Instalala abriendo PowerShell como Administrador y ejecutando:", flush=True)
            print("      wsl --install -d Ubuntu", flush=True)
            sys.exit(1)
        print(f"  [OK] Distribucion WSL detectada: {ubuntu_distro}", flush=True)
    except FileNotFoundError:
        print("  [!] ERROR: El comando 'wsl' no esta disponible en este sistema.", flush=True)
        sys.exit(1)
    except Exception as e:
        print(f"  [!] ERROR comprobando WSL: {e}", flush=True)
        sys.exit(1)

    if skip_windows:
        print("\n  [*] Omitiendo fuentes y Windows Terminal (--skip-windows activo).", flush=True)
    else:
        install_fonts_windows()
        configure_windows_terminal(ubuntu_distro)
        configure_wslconfig()

    print("\n=== [3/4] Instalando / actualizando herramientas V3 Pro en WSL (Ubuntu) ===", flush=True)
    root_script = """set -e
cd /root 2>/dev/null || true
export DEBIAN_FRONTEND=noninteractive
command -v add-apt-repository >/dev/null 2>&1 && add-apt-repository -y universe 2>/dev/null || true
cat << 'SYSCTLEOF' > /etc/sysctl.d/99-cyberpunk-perf.conf
vm.vfs_cache_pressure = 50
vm.swappiness = 10
SYSCTLEOF
sysctl -p /etc/sysctl.d/99-cyberpunk-perf.conf 2>/dev/null || true
if [ -z "$(find /var/lib/apt/lists -maxdepth 1 -mmin -120 2>/dev/null)" ]; then
    apt-get update -y || true
fi
APT_PKGS="curl wget xz-utils git fzf zoxide bat btop gpg nmap tcpdump jq dnsutils ripgrep fd-find build-essential tealdeer du-dust git-delta cmatrix grc tty-clock micro tmux unzip 7zip"
apt-get install -y $APT_PKGS || {
    echo "[!] Algun paquete no esta disponible; instalando uno a uno..."
    for _p in $APT_PKGS; do apt-get install -y "$_p" || echo "     [!] Paquete omitido: $_p"; done
}
[ -f /etc/default/grc ] && sed -i 's/GRC_ALIASES=false/GRC_ALIASES=true/' /etc/default/grc || true

# Configurar automount en /etc/wsl.conf si no existe
if ! grep -F -q '[automount]' /etc/wsl.conf 2>/dev/null; then
    cat << 'WSLCONFEOF' >> /etc/wsl.conf

[automount]
enabled = true
options = "metadata,case=off"
WSLCONFEOF
fi

# Fastfetch
if ! which fastfetch >/dev/null 2>&1; then
    apt-get install -y fastfetch 2>/dev/null || {
        ARCH=$(dpkg --print-architecture 2>/dev/null || echo "amd64")
        TEMP_DEB=$(mktemp /tmp/fastfetch_XXXXXX.deb)
        curl -sL "https://github.com/fastfetch-cli/fastfetch/releases/latest/download/fastfetch-linux-${ARCH}.deb" -o "$TEMP_DEB" && dpkg -i "$TEMP_DEB" 2>/dev/null || apt-get install -f -y
        rm -f "$TEMP_DEB"
    }
fi

# eza repo
mkdir -p /etc/apt/keyrings
wget -qO- https://raw.githubusercontent.com/eza-community/eza/main/deb.asc | gpg --dearmor --yes -o /etc/apt/keyrings/gierens.gpg
echo "deb [signed-by=/etc/apt/keyrings/gierens.gpg] http://deb.gierens.de stable main" > /etc/apt/sources.list.d/gierens.list
apt-get update -y || true
apt-get install -y eza

# Starship
curl -sS https://starship.rs/install.sh | sh -s -- -y

# Lazydocker
DIR=/usr/local/bin bash -c "$(curl -fsSL https://raw.githubusercontent.com/jesseduffield/lazydocker/master/scripts/install_update_linux.sh)"

# Lazygit (V3 Pro)
if ! which lazygit >/dev/null 2>&1; then
    ARCH=$(dpkg --print-architecture 2>/dev/null || echo "amd64")
    case "$ARCH" in
        amd64) LG_ARCH="x86_64" ;;
        arm64) LG_ARCH="arm64" ;;
        *) LG_ARCH="x86_64" ;;
    esac
    LAZYGIT_VERSION=$(curl -s "https://api.github.com/repos/jesseduffield/lazygit/releases/latest" | grep -Po '"tag_name": "v\\K[^"]*' || echo "0.44.1")
    curl -sLo /tmp/lazygit.tar.gz "https://github.com/jesseduffield/lazygit/releases/latest/download/lazygit_${LAZYGIT_VERSION}_Linux_${LG_ARCH}.tar.gz" 2>/dev/null || curl -sLo /tmp/lazygit.tar.gz "https://github.com/jesseduffield/lazygit/releases/download/v0.44.1/lazygit_0.44.1_Linux_${LG_ARCH}.tar.gz"
    tar -xf /tmp/lazygit.tar.gz -C /tmp lazygit 2>/dev/null || true
    if [ -f /tmp/lazygit ]; then
        install /tmp/lazygit /usr/local/bin
        rm -f /tmp/lazygit /tmp/lazygit.tar.gz
    fi
fi

# Glow Markdown Viewer (V3 Pro)
if ! which glow >/dev/null 2>&1; then
    mkdir -p /etc/apt/keyrings
    curl -fsSL https://repo.charm.sh/apt/gpg.key | gpg --dearmor --yes -o /etc/apt/keyrings/charm.gpg 2>/dev/null || true
    echo "deb [signed-by=/etc/apt/keyrings/charm.gpg] https://repo.charm.sh/apt/ * *" > /etc/apt/sources.list.d/charm.list
    apt-get update -y >/dev/null 2>&1 || true
    apt-get install -y glow >/dev/null 2>&1 || true
fi
"""
    subprocess.run(["wsl", "-d", ubuntu_distro, "-u", "root", "bash"], input=root_script.replace("\r\n", "\n").encode("utf-8"), check=True)
    print("  [OK] Herramientas del sistema V3 Pro actualizadas correctamente.", flush=True)

    print("\n=== [4/4] Configurando entorno de usuario V3.1 Turbo (Linux-First) en WSL ===", flush=True)
    user_script = f"""set -e
cd "$HOME"

# Backup previo de configuraciones que se van a sobrescribir
_bk="$HOME/.terminal_setup_backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p "$_bk"
for _f in .bashrc .gitconfig .blerc .tmux.conf .inputrc .config/starship.toml .config/fastfetch/config.jsonc .config/micro/settings.json .config/lazygit/config.yml; do
    if [ -f "$HOME/$_f" ]; then (cd "$HOME" && cp --parents "$_f" "$_bk/"); fi
done
unset _f

# Actualizar cache de tldr
command -v tldr >/dev/null 2>&1 && tldr --update >/dev/null 2>&1 || true

# ble.sh
if [ ! -f "$HOME/.local/share/blesh/ble.sh" ]; then
    mkdir -p /tmp/blesh_install && cd /tmp/blesh_install
    curl -fsSL https://github.com/akinomyoga/ble.sh/releases/download/nightly/ble-nightly.tar.xz | tar xJf -
    mkdir -p "$HOME/.local/share/blesh"
    cp -rf ble-nightly/* "$HOME/.local/share/blesh/"
    cd "$HOME"
    rm -rf /tmp/blesh_install
fi
TERM=xterm-256color bash -c "source \\"$HOME/.local/share/blesh/ble.sh\\" --noattach" >/dev/null 2>&1 || true

echo "set completion-ignore-case on" > "$HOME/.inputrc"

# Suprimir MOTD de Ubuntu
touch "$HOME/.hushlogin"

cat << 'EOF' > "$HOME/.gitconfig.cyberpunk"
[core]
    pager = delta
    untrackedCache = true

[feature]
    manyFiles = true

[interactive]
    diffFilter = delta --color-only

[delta]
    navigate = true
    side-by-side = true
    line-numbers = true
    syntax-theme = Dracula
    plus-style = "syntax #003319"
    minus-style = "syntax #330019"

[merge]
    conflictstyle = diff3

[diff]
    colorMoved = default
EOF

git config --global --get-all include.path 2>/dev/null | grep -qx "$HOME/.gitconfig.cyberpunk" || git config --global --add include.path "$HOME/.gitconfig.cyberpunk"

cat << 'EOF' > "$HOME/.blerc"
{BLERC_CONFIG}EOF

# btop cyberpunk theme
mkdir -p "$HOME/.config/btop/themes"
cat << 'EOF' > "$HOME/.config/btop/themes/cyberpunk.theme"
theme[main_bg]=""
theme[main_fg]="#e0f7fa"
theme[title]="#00f0ff"
theme[hi_fg]="#ff0055"
theme[selected_bg]="#1a102f"
theme[selected_fg]="#00ff9f"
theme[inactive_fg]="#4a446a"
theme[graph_text]="#ffe600"
theme[meter_bg]="#120e24"
theme[proc_misc]="#b026ff"
theme[cpu_box]="#00f0ff"
theme[cpu_core]="#ff0055"
theme[cpu_temp]="#ffe600"
theme[mem_box]="#b026ff"
theme[net_box]="#00ff9f"
theme[proc_box]="#ff0055"
theme[temp_start]="#00ff9f"
theme[temp_mid]="#ffe600"
theme[temp_end]="#ff0055"
theme[cpu_start]="#00f0ff"
theme[cpu_mid]="#b026ff"
theme[cpu_end]="#ff0055"
theme[free_start]="#00ff9f"
theme[free_mid]="#00f0ff"
theme[free_end]="#b026ff"
theme[cached_start]="#b026ff"
theme[cached_mid]="#ff0055"
theme[cached_end]="#ffe600"
theme[available_start]="#00ff9f"
theme[available_mid]="#00f0ff"
theme[available_end]="#b026ff"
theme[used_start]="#00f0ff"
theme[used_mid]="#b026ff"
theme[used_end]="#ff0055"
theme[download_start]="#00f0ff"
theme[download_mid]="#00ff9f"
theme[download_end]="#ffe600"
theme[upload_start]="#b026ff"
theme[upload_mid]="#ff0055"
theme[upload_end]="#ffe600"
theme[process_start]="#00f0ff"
theme[process_mid]="#b026ff"
theme[process_end]="#ff0055"
EOF

mkdir -p "$HOME/.config/btop"
if [ ! -f "$HOME/.config/btop/btop.conf" ] || ! grep -q 'color_theme = "cyberpunk"' "$HOME/.config/btop/btop.conf"; then
    echo 'color_theme = "cyberpunk"' > "$HOME/.config/btop/btop.conf"
    echo 'theme_background = False' >> "$HOME/.config/btop/btop.conf"
fi

mkdir -p "$HOME/.config"
cat << 'EOF' > "$HOME/.config/starship.toml"
{STARSHIP_CONFIG}EOF

mkdir -p "$HOME/.config/fastfetch"
cat << 'EOF' > "$HOME/.config/fastfetch/alextec_oni.txt"
{FASTFETCH_ASCII}EOF

cat << 'EOF' > "$HOME/.config/fastfetch/config.jsonc"
{FASTFETCH_CONFIG}EOF

cat << 'EOF' > "$HOME/.tmux.conf"
{TMUX_CONFIG}EOF

mkdir -p "$HOME/.config/micro/colorschemes"
cat << 'EOF' > "$HOME/.config/micro/colorschemes/cyberpunk.micro"
{MICRO_THEME}EOF

mkdir -p "$HOME/.config/micro"
cat << 'EOF' > "$HOME/.config/micro/settings.json"
{MICRO_CONFIG}EOF

mkdir -p "$HOME/.config/lazygit"
cat << 'EOF' > "$HOME/.config/lazygit/config.yml"
{LAZYGIT_CONFIG}EOF

if grep -q "# --- CYBERPUNK CONFIG ---" "$HOME/.bashrc"; then
    if grep -q "# --- END CYBERPUNK CONFIG ---" "$HOME/.bashrc"; then
        sed -i '/# --- CYBERPUNK CONFIG ---/,/# --- END CYBERPUNK CONFIG ---/d' "$HOME/.bashrc"
    else
        sed -i '/# --- CYBERPUNK CONFIG ---/,$d' "$HOME/.bashrc"
    fi
fi

cat << 'EOF' >> "$HOME/.bashrc"

{BASHRC_CONFIG}
# --- END CYBERPUNK CONFIG ---
EOF

sed -i 's/\r$//' "$HOME/.bashrc"

# Pre-generar cache de starship y zoxide para inicio instantaneo
mkdir -p "$HOME/.cache"
command -v starship >/dev/null 2>&1 && starship init bash --print-full-init > "$HOME/.cache/starship_init.bash" 2>/dev/null || true
command -v zoxide >/dev/null 2>&1 && zoxide init bash > "$HOME/.cache/zoxide_init.bash" 2>/dev/null || true
"""
    subprocess.run(["wsl", "-d", ubuntu_distro, "bash"], input=user_script.replace("\r\n", "\n").encode("utf-8"), check=True)
    print("  [OK] Configuracion de usuario en WSL completada.", flush=True)

    print("\n🚀 ¡Instalacion Cyberpunk V3.1 Turbo (Linux-First) completada con exito!", flush=True)
    print("Cierra y vuelve a abrir Windows Terminal para disfrutar del nuevo entorno.", flush=True)


def get_target_home():
    sudo_user = os.environ.get("SUDO_USER")
    if sudo_user:
        try:
            import pwd
            return pwd.getpwnam(sudo_user).pw_dir
        except Exception:
            return os.path.expanduser(f"~{sudo_user}")
    return os.path.expanduser("~")


def fix_ownership(path):
    sudo_user = os.environ.get("SUDO_USER")
    if sudo_user and hasattr(os, "chown"):
        try:
            import pwd
            pw = pwd.getpwnam(sudo_user)
            os.chown(path, pw.pw_uid, pw.pw_gid)
            for root, dirs, files in os.walk(path):
                for d in dirs:
                    os.chown(os.path.join(root, d), pw.pw_uid, pw.pw_gid)
                for f in files:
                    os.chown(os.path.join(root, f), pw.pw_uid, pw.pw_gid)
        except Exception as e:
            print(f"  [!] Aviso: no se pudo cambiar el propietario de {path}: {e}", flush=True)


def setup_native_linux():
    print("=== Configurando en Linux Nativo (V3 Pro) ===", flush=True)
    target_home = get_target_home()

    # 1. Fuentes
    print("\n=== [1/3] Instalando fuentes (JetBrainsMono NF & MesloLGS NF) ===", flush=True)
    fonts_dir = os.path.join(target_home, ".local", "share", "fonts")
    os.makedirs(fonts_dir, exist_ok=True)

    # Descarga e instalacion de JetBrainsMono NF (.tar.xz)
    jbm_fonts = [
        "JetBrainsMonoNerdFont-Regular.ttf",
        "JetBrainsMonoNerdFont-Bold.ttf",
        "JetBrainsMonoNerdFont-Italic.ttf",
        "JetBrainsMonoNerdFont-BoldItalic.ttf",
    ]
    missing_jbm = [f for f in jbm_fonts if not os.path.exists(os.path.join(fonts_dir, f))]
    if missing_jbm:
        archive_url = "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/JetBrainsMono.tar.xz"
        tmp_archive = os.path.join(tempfile.gettempdir(), "jbm_linux_setup.tar.xz")
        try:
            print("  -> Descargando JetBrainsMono.tar.xz para Linux...", flush=True)
            req = urllib.request.Request(archive_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp, open(tmp_archive, "wb") as out_f:
                shutil.copyfileobj(resp, out_f)
            with tarfile.open(tmp_archive, "r:xz") as tar:
                for member in tar.getmembers():
                    if member.name in jbm_fonts:
                        dest_path = os.path.join(fonts_dir, member.name)
                        with tar.extractfile(member) as src, open(dest_path, "wb") as dst:
                            dst.write(src.read())
            print("  [OK] Fuentes JetBrainsMono NF extraidas con exito.", flush=True)
        except Exception as e:
            print(f"     [!] Error descargando fuentes JetBrainsMono: {e}", flush=True)
        finally:
            if os.path.exists(tmp_archive):
                try: os.remove(tmp_archive)
                except Exception: pass

    # Fuentes complementarias individuales (MesloLGS)
    for font_name, url in FONTS.items():
        if not url.endswith(".tar.xz"):
            dest_path = os.path.join(fonts_dir, font_name)
            if not os.path.exists(dest_path):
                print(f"  -> Descargando {font_name}...", flush=True)
                try:
                    part_path = dest_path + ".part"
                    req_f = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req_f, timeout=30) as resp_f, open(part_path, "wb") as out_f2:
                        shutil.copyfileobj(resp_f, out_f2)
                    os.replace(part_path, dest_path)
                except Exception as e:
                    print(f"     [!] Error descargando {font_name}: {e}", flush=True)

    fix_ownership(fonts_dir)
    try:
        subprocess.run(["fc-cache", "-f", fonts_dir], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        pass
    print(f"  [OK] Fuentes registradas en {fonts_dir}.", flush=True)

    # 2. Paquetes del sistema
    print("\n=== [2/3] Instalando herramientas del sistema V3 Pro ===", flush=True)
    is_root = os.geteuid() == 0 if hasattr(os, "geteuid") else False
    if not is_root and shutil.which("sudo") is None:
        print("  [!] Error: 'sudo' no esta instalado en este sistema.", flush=True)
        print("      Por favor ejecuta este instalador como usuario root.", flush=True)
        sys.exit(1)
    sudo_prefix = [] if is_root else ["sudo"]
    if shutil.which("apt-get") is None:
        print("  [!] Error: este instalador solo soporta distribuciones con apt (Debian/Ubuntu/Mint).", flush=True)
        sys.exit(1)

    subprocess.run(sudo_prefix + ["apt-get", "update", "-y"], check=False)
    pkgs = ["curl", "wget", "xz-utils", "git", "fzf", "zoxide", "bat", "btop", "gpg", "fontconfig", "nmap", "tcpdump", "jq", "dnsutils", "ripgrep", "fd-find", "build-essential", "tealdeer", "du-dust", "git-delta", "cmatrix", "grc", "tty-clock", "micro", "tmux", "unzip", "7zip"]
    res_pk = subprocess.run(sudo_prefix + ["apt-get", "install", "-y"] + pkgs, check=False)
    if res_pk.returncode != 0:
        print("  [!] Algun paquete no esta disponible; instalando uno a uno...", flush=True)
        for pk in pkgs:
            if subprocess.run(sudo_prefix + ["apt-get", "install", "-y", pk], check=False).returncode != 0:
                print(f"     [!] Paquete omitido: {pk}", flush=True)
    subprocess.run(sudo_prefix + ["sed", "-i", "s/GRC_ALIASES=false/GRC_ALIASES=true/", "/etc/default/grc"], check=False)

    # Fastfetch
    if subprocess.run(["which", "fastfetch"], capture_output=True).returncode != 0:
        res = subprocess.run(sudo_prefix + ["apt-get", "install", "-y", "fastfetch"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0:
            ff_script = """set -e
ARCH=$(dpkg --print-architecture 2>/dev/null || echo "amd64")
curl -sLO "https://github.com/fastfetch-cli/fastfetch/releases/latest/download/fastfetch-linux-${ARCH}.deb"
dpkg -i "fastfetch-linux-${ARCH}.deb" || apt-get install -f -y
rm -f "fastfetch-linux-${ARCH}.deb"
"""
            subprocess.run(sudo_prefix + ["bash", "-c", ff_script], check=False)

    # eza repo
    eza_script = """set -e
mkdir -p /etc/apt/keyrings
wget -qO- https://raw.githubusercontent.com/eza-community/eza/main/deb.asc | gpg --dearmor --yes -o /etc/apt/keyrings/gierens.gpg
echo "deb [signed-by=/etc/apt/keyrings/gierens.gpg] http://deb.gierens.de stable main" > /etc/apt/sources.list.d/gierens.list
apt-get update -y || true
apt-get install -y eza
"""
    subprocess.run(sudo_prefix + ["bash", "-c", eza_script], check=True)

    # starship & lazydocker
    install_tools_cmd = """
curl -sS https://starship.rs/install.sh | sh -s -- -y
DIR=/usr/local/bin bash -c "$(curl -fsSL https://raw.githubusercontent.com/jesseduffield/lazydocker/master/scripts/install_update_linux.sh)"
"""
    subprocess.run(sudo_prefix + ["bash", "-c", install_tools_cmd], check=True)

    # lazygit
    lazygit_install_cmd = """
if ! which lazygit >/dev/null 2>&1; then
    ARCH=$(dpkg --print-architecture 2>/dev/null || echo "amd64")
    case "$ARCH" in
        amd64) LG_ARCH="x86_64" ;;
        arm64) LG_ARCH="arm64" ;;
        *) LG_ARCH="x86_64" ;;
    esac
    LAZYGIT_VERSION=$(curl -s "https://api.github.com/repos/jesseduffield/lazygit/releases/latest" | grep -Po '"tag_name": "v\\K[^"]*' || echo "0.44.1")
    curl -sLo /tmp/lazygit.tar.gz "https://github.com/jesseduffield/lazygit/releases/latest/download/lazygit_${LAZYGIT_VERSION}_Linux_${LG_ARCH}.tar.gz" 2>/dev/null || curl -sLo /tmp/lazygit.tar.gz "https://github.com/jesseduffield/lazygit/releases/download/v0.44.1/lazygit_0.44.1_Linux_${LG_ARCH}.tar.gz"
    tar -xf /tmp/lazygit.tar.gz -C /tmp lazygit 2>/dev/null || true
    if [ -f /tmp/lazygit ]; then
        install /tmp/lazygit /usr/local/bin
        rm -f /tmp/lazygit /tmp/lazygit.tar.gz
    fi
fi
"""
    subprocess.run(sudo_prefix + ["bash", "-c", lazygit_install_cmd], check=False)

    # glow
    glow_install_cmd = """
if ! which glow >/dev/null 2>&1; then
    mkdir -p /etc/apt/keyrings
    curl -fsSL https://repo.charm.sh/apt/gpg.key | gpg --dearmor --yes -o /etc/apt/keyrings/charm.gpg 2>/dev/null || true
    echo "deb [signed-by=/etc/apt/keyrings/charm.gpg] https://repo.charm.sh/apt/ * *" > /etc/apt/sources.list.d/charm.list
    apt-get update -y >/dev/null 2>&1 || true
    apt-get install -y glow >/dev/null 2>&1 || true
fi
"""
    subprocess.run(sudo_prefix + ["bash", "-c", glow_install_cmd], check=False)
    print("  [OK] Herramientas del sistema V3 Pro instaladas correctamente.", flush=True)

    # 3. Entorno de usuario
    print("\n=== [3/3] Configurando entorno de usuario V3.1 Turbo (Linux-First) ===", flush=True)
    backup_root = os.path.join(target_home, ".terminal_setup_backups")
    backup_dir = os.path.join(backup_root, time.strftime("%Y%m%d_%H%M%S"))
    for rel in (".bashrc", ".gitconfig", ".blerc", ".tmux.conf", ".inputrc", ".config/starship.toml",
                ".config/fastfetch/config.jsonc", ".config/micro/settings.json", ".config/lazygit/config.yml"):
        src_p = os.path.join(target_home, *rel.split("/"))
        if os.path.isfile(src_p):
            dst_p = os.path.join(backup_dir, *rel.split("/"))
            os.makedirs(os.path.dirname(dst_p), exist_ok=True)
            shutil.copy2(src_p, dst_p)
    if os.path.isdir(backup_root):
        fix_ownership(backup_root)
    blesh_dir = os.path.join(target_home, ".local", "share", "blesh")
    if not os.path.exists(blesh_dir):
        print("  -> Descargando ble.sh...", flush=True)
        ble_script = f"""set -e
mkdir -p /tmp/blesh_install && cd /tmp/blesh_install
curl -fsSL https://github.com/akinomyoga/ble.sh/releases/download/nightly/ble-nightly.tar.xz | tar xJf -
mkdir -p "{blesh_dir}"
cp -rf ble-nightly/* "{blesh_dir}/"
cd "$HOME"
rm -rf /tmp/blesh_install
"""
        subprocess.run(["bash", "-c", ble_script], check=True)
        fix_ownership(blesh_dir)

    inputrc_path = os.path.join(target_home, ".inputrc")
    with open(inputrc_path, "w", encoding="utf-8") as f:
        f.write("set completion-ignore-case on\n")
    fix_ownership(inputrc_path)

    hushlogin_path = os.path.join(target_home, ".hushlogin")
    with open(hushlogin_path, "w", encoding="utf-8") as f:
        f.write("")
    fix_ownership(hushlogin_path)

    blerc_path = os.path.join(target_home, ".blerc")
    with open(blerc_path, "w", encoding="utf-8") as f:
        f.write(BLERC_CONFIG)
    fix_ownership(blerc_path)

    config_dir = os.path.join(target_home, ".config")
    os.makedirs(config_dir, exist_ok=True)
    starship_path = os.path.join(config_dir, "starship.toml")
    with open(starship_path, "w", encoding="utf-8") as f:
        f.write(STARSHIP_CONFIG)
    fix_ownership(starship_path)

    ff_dir = os.path.join(target_home, ".config", "fastfetch")
    os.makedirs(ff_dir, exist_ok=True)
    with open(os.path.join(ff_dir, "alextec_oni.txt"), "w", encoding="utf-8") as f:
        f.write(FASTFETCH_ASCII)
    with open(os.path.join(ff_dir, "config.jsonc"), "w", encoding="utf-8") as f:
        f.write(FASTFETCH_CONFIG)
    fix_ownership(ff_dir)

    tmux_path = os.path.join(target_home, ".tmux.conf")
    with open(tmux_path, "w", encoding="utf-8") as f:
        f.write(TMUX_CONFIG)
    fix_ownership(tmux_path)

    micro_dir = os.path.join(target_home, ".config", "micro")
    os.makedirs(micro_dir, exist_ok=True)
    micro_colors_dir = os.path.join(micro_dir, "colorschemes")
    os.makedirs(micro_colors_dir, exist_ok=True)
    with open(os.path.join(micro_colors_dir, "cyberpunk.micro"), "w", encoding="utf-8") as f:
        f.write(MICRO_THEME)
    micro_path = os.path.join(micro_dir, "settings.json")
    with open(micro_path, "w", encoding="utf-8") as f:
        f.write(MICRO_CONFIG)
    fix_ownership(micro_dir)

    lg_dir = os.path.join(target_home, ".config", "lazygit")
    os.makedirs(lg_dir, exist_ok=True)
    with open(os.path.join(lg_dir, "config.yml"), "w", encoding="utf-8") as f:
        f.write(LAZYGIT_CONFIG)
    fix_ownership(lg_dir)

    bashrc_path = os.path.join(target_home, ".bashrc")
    if os.path.exists(bashrc_path):
        with open(bashrc_path, "r", encoding="utf-8") as f:
            content = f.read()
        if "# --- CYBERPUNK CONFIG ---" in content:
            if "# --- END CYBERPUNK CONFIG ---" in content:
                content = re.sub(r"# --- CYBERPUNK CONFIG ---.*?# --- END CYBERPUNK CONFIG ---\n?", "", content, flags=re.S).rstrip()
            else:
                content = content.split("# --- CYBERPUNK CONFIG ---")[0].rstrip()
    else:
        content = ""

    with open(bashrc_path, "w", encoding="utf-8") as f:
        f.write(content + "\n\n" + BASHRC_CONFIG + "\n# --- END CYBERPUNK CONFIG ---\n")
    fix_ownership(bashrc_path)
    fix_ownership(config_dir)

    print("  [OK] Entorno de usuario V3.1 Turbo (Linux-First) configurado.", flush=True)
    print("\n🚀 ¡Instalacion V3.1 en Linux Nativo completada con exito!", flush=True)


def _proc_version_is_microsoft():
    try:
        with open("/proc/version", "r", errors="ignore") as pv:
            return "microsoft" in pv.read().lower()
    except OSError:
        return False


def main():
    print("=" * 60, flush=True)
    print("   CYBERPUNK NETRUNNER - TERMINAL SETUP (EDICION TURBO // LINUX-FIRST (ALTO RENDIMIENTO))", flush=True)
    print("=" * 60, flush=True)

    if "-h" in sys.argv or "--help" in sys.argv:
        print("\nUso del instalador V3.1 Turbo (Linux-First):")
        print("    python terminal_turbo.py [OPCIONES]      (o en Linux: bash terminal_turbo.py)\n")
        print("Opciones disponibles:")
        print("    (sin argumentos)   Abre el menu interactivo segun el sistema operativo.")
        print("    --wsl              Instala en Windows Terminal + WSL (Ubuntu).")
        print("    --only-wsl         Instala solo dentro de WSL (omite fuentes y Windows Terminal).")
        print("    --skip-windows     Alias de --only-wsl.")
        print("    --linux, --native  Instala la configuracion completa en Linux nativo.")
        print("    -h, --help         Muestra este mensaje de ayuda.\n")
        return

    is_wsl = not IS_WINDOWS and (
        os.path.exists("/proc/sys/fs/binfmt_misc/WSLCommandLine")
        or bool(os.environ.get("WSL_DISTRO_NAME"))
        or _proc_version_is_microsoft()
    )

    if "--only-wsl" in sys.argv or "--skip-windows" in sys.argv:
        if IS_WINDOWS:
            setup_wsl(skip_windows=True)
        else:
            setup_native_linux()
        return

    if "--wsl" in sys.argv:
        if IS_WINDOWS:
            setup_wsl(skip_windows=False)
        else:
            print("[*] Ejecutando configuracion directa dentro de WSL...", flush=True)
            setup_native_linux()
        return

    if "--linux" in sys.argv or "--native" in sys.argv:
        if IS_WINDOWS:
            print("\n[*] Este archivo 'terminal_turbo.py' es universal.")
            print("    Para instalar en Linux nativo, ejecuta:", flush=True)
            print("        python3 terminal_turbo.py   (o: bash terminal_turbo.py)\n", flush=True)
        else:
            setup_native_linux()
        return

    # Modo interactivo
    if IS_WINDOWS:
        print("\nEntorno detectado: Windows", flush=True)
        print("\n¿Donde deseas instalar la configuracion V3.1 Turbo (Linux-First)?", flush=True)
        print("  [1] WSL (Ubuntu) + Windows Terminal (Instalacion inteligente / detecta lo ya instalado)", flush=True)
        print("  [2] Solo WSL (Omitir fuentes y configuracion de Windows Terminal)", flush=True)
        print("  [3] Informacion para Linux Nativo / Llevar a otra maquina", flush=True)
        print("  [4] Salir", flush=True)

        try:
            choice = input("\nElige una opcion [1/2/3/4] (Por defecto 1): ").strip()
        except EOFError:
            choice = "1"

        if choice in ("", "1"):
            setup_wsl(skip_windows=False)
        elif choice == "2":
            setup_wsl(skip_windows=True)
        elif choice == "3":
            print("\n" + "=" * 55, flush=True)
            print("🚀 ARCHIVO UNIVERSAL TODO-EN-UNO V3.1 AESTHETIC", flush=True)
            print("=" * 55, flush=True)
            print("Para llevarlo a otra maquina con Linux (Ubuntu, Debian, Fedora, Arch, Mint):", flush=True)
            print("  1. Copia este archivo 'terminal_turbo.py' a la otra maquina.", flush=True)
            print("  2. Ejecutalo en una terminal con cualquiera de estos comandos:", flush=True)
            print("       python3 terminal_turbo.py", flush=True)
            print("       bash terminal_turbo.py", flush=True)
            print("       ./terminal_turbo.py", flush=True)
        else:
            print("Operacion cancelada.", flush=True)

        if sys.stdin.isatty():
            try:
                input("\nPresiona Enter para finalizar...")
            except Exception:
                pass
    elif is_wsl:
        print("\nEntorno detectado: WSL (Ubuntu sobre Windows)", flush=True)
        print("\n¿Que deseas hacer?", flush=True)
        print("  [1] Actualizar este entorno WSL a la Edicion V3.1 Turbo (Linux-First)", flush=True)
        print("  [2] Salir", flush=True)

        try:
            choice = input("\nElige una opcion [1/2] (Por defecto 1): ").strip()
        except EOFError:
            choice = "1"

        if choice in ("", "1"):
            setup_native_linux()
        else:
            print("Operacion cancelada.", flush=True)
    else:
        print("\nEntorno detectado: Linux Nativo", flush=True)
        print("\n¿Deseas configurar este Linux con la Edicion V3.1 Turbo (Linux-First)?", flush=True)
        print("  [1] Si, instalar Cyberpunk V3.1 Turbo (Linux-First)", flush=True)
        print("  [2] Salir", flush=True)

        try:
            choice = input("\nElige una opcion [1/2] (Por defecto 1): ").strip()
        except EOFError:
            choice = "1"

        if choice in ("", "1"):
            setup_native_linux()
        else:
            print("Operacion cancelada.", flush=True)


if __name__ == "__main__":
    main()
