#!/usr/bin/env python3
# -*- coding: utf-8 -*-
''''true
# --- UNIVERSAL BASH / PYTHON BOOTSTRAP ---
# Ejecutable directamente con: python setup_terminal_pro.py o bash setup_terminal_pro.py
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
================================================================================
     ALEXTEC // STUDIO PRO (CLAY SLATE) - TERMINAL PROVISIONER (V4.0)
================================================================================
 Arquitectura de terminal profesional, minimalista y de latencia cero.
 Diseñado bajo estándares de ingeniería Unix/Linux y arquitectura modular:
   - Cero dependencias externas de Python (100% librería estándar).
   - Guardia POSIX estricta contra rotura de sesiones no interactivas (SCP/SFTP).
   - Navegación Bimodal completa:
       * cdev / cdw_ext4 : Espacio nativo en Linux ext4 (15x I/O para compilación)
       * cdw / cdd / cdp : Saltos directos a Windows (Usuario, Descargas, GitHub)
       * mnt             : Raíz de discos de Windows (/mnt)
       * opgx            : Lanzador nativo de Opera GX en Windows
   - Optimizaciones de teclado 'ThinkPad Zero-Latency' en ble.sh sin romper el
     resaltado de errores sintácticos.
   - Starship multicápsula Pro con command_timeout optimizado (<30ms).
   - Fastfetch C-native (<15ms) con telemetría sobria, colores vivos y discos (/mnt).
   - Vim 9+ con TrueColor y resaltado sintáctico completo para Python.
   - eza con tema nativo YAML y paleta calibrada anti-falsos positivos en /mnt.
   - Sistema de snapshots automáticos y reversión instantánea (--rollback).
   - Configuración directa sobre el perfil nativo de Windows Terminal: "Ubuntu".
================================================================================
"""

import os
import sys
import json
import shutil
import subprocess
import datetime
import re
import hashlib
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# --- CONSTANTES GLOBALES DE PLATAFORMA ---
IS_WINDOWS = sys.platform == "win32"
SCRIPT_VERSION = "4.0.0-PRO"

# --- PALETA CROMÁTICA: CLAY SLATE (tonos cálidos: clay, kraft, manilla, oliva, sky, cactus, fig sobre slate) ---
THEME_PALETTE = {
    "name": "Clay Slate",
    "background": "#1f1e1d",
    "foreground": "#f0eee6",
    "black": "#1f1e1d",
    "red": "#c9585f",
    "green": "#8ba370",
    "yellow": "#d4a27f",
    "blue": "#6a9bcb",
    "purple": "#c46686",
    "cyan": "#bcd1ca",
    "white": "#e8e6dc",
    "brightBlack": "#87867f",
    "brightRed": "#de7367",
    "brightGreen": "#a3b87f",
    "brightYellow": "#ebdbbc",
    "brightBlue": "#9dbfe0",
    "brightPurple": "#d98aa6",
    "brightCyan": "#d3e3dd",
    "brightWhite": "#faf9f5",
    "cursorColor": "#d97757",
    "selectionBackground": "#4a3b33"
}

# --- CONFIGURACIÓN STARSHIP PRO (ZERO-LATENCY BALANCED) ---
STARSHIP_PRO_CONFIG = """# ~/.config/starship.toml - Clay Slate
add_newline = true
scan_timeout = 20
command_timeout = 45

format = \"\"\"
[╭─](bold #87867f)[](fg:#d97757)[ 󰌽 alex_@station ](bold fg:#1f1e1d bg:#d97757)[](fg:#d97757 bg:#30302e)$directory$git_branch$git_status$docker_context$python$rust$golang$nodejs$jobs$cmd_duration[](fg:#30302e)
[╰─](bold #87867f)$status$character\"\"\"

[directory]
truncation_length = 3
truncate_to_repo = true
fish_style_pwd_dir_length = 1
format = "[  ](bold fg:#ebdbbc bg:#30302e)[$path ](bold fg:#9dbfe0 bg:#30302e)"

[git_branch]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$branch ](bold fg:#8ba370 bg:#30302e)"

[git_status]
disabled = false
ignore_submodules = true
format = "[$all_status$ahead_behind ](bold fg:#d4a27f bg:#30302e)"
conflicted = "✖ "
ahead = "⇡${count} "
behind = "⇣${count} "
diverged = "⇕⇡${ahead_count}⇣${behind_count} "
untracked = "?${count} "
modified = "!${count} "
staged = "+${count} "
renamed = "»${count} "
deleted = "✘${count} "

[docker_context]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$context ](bold fg:#bcd1ca bg:#30302e)"

[python]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$virtualenv ](bold fg:#6a9bcb bg:#30302e)"

[rust]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$version ](bold fg:#d4a27f bg:#30302e)"

[golang]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$version ](bold fg:#bcd1ca bg:#30302e)"

[nodejs]
symbol = " "
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$version ](bold fg:#8ba370 bg:#30302e)"

[jobs]
symbol = "⏳ "
threshold = 1
format = "[│ ](fg:#87867f bg:#30302e)[$symbol$number ](bold fg:#ebdbbc bg:#30302e)"

[cmd_duration]
min_time = 2000
format = "[│ ](fg:#87867f bg:#30302e)[⏱ $duration ](bold fg:#d4a27f bg:#30302e)"

[status]
disabled = false
format = "[✖ CODE: $status ](bold #c9585f)"

[character]
success_symbol = "[❯](bold #8ba370) "
error_symbol = "[✖ ❯](bold #c9585f) "
"""

# --- FASTFETCH CONFIG (STUDIO SLATE PRO) ---
FASTFETCH_ASCII_PRO = """$1       ╭────────╮
$1  󰌽    │  ALEX  │
$1 󰌽 󰌽   │  DEV   │
$1󰌽   󰌽  │  STN   │
$1 󰌽 󰌽   ╰────────╯
$1  󰌽    
"""

FASTFETCH_CONFIG_PRO = {
    "$schema": "https://github.com/fastfetch-cli/fastfetch/raw/dev/doc/json_schema.json",
    "logo": {
        "type": "small",
        "padding": {
            "top": 1,
            "left": 2,
            "right": 3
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
        {"type": "os", "key": "OS", "keyColor": "38;2;106;155;203"},
        {"type": "kernel", "key": "Kernel", "keyColor": "38;2;188;209;202"},
        {"type": "uptime", "key": "Uptime", "keyColor": "38;2;139;163;112"},
        {"type": "cpu", "key": "CPU", "keyColor": "38;2;196;102;134"},
        {"type": "gpu", "key": "GPU", "keyColor": "38;2;196;102;134"},
        {"type": "memory", "key": "Memory", "keyColor": "38;2;212;162;127"},
        {"type": "disk", "key": "Disk ({mountpoint})", "keyColor": "38;2;212;162;127"},
        {"type": "localip", "key": "IP", "keyColor": "38;2;188;209;202"},
        {
            "type": "custom",
            "format": "────────────────────────────────────────"
        },
        "colors"
    ]
}

# --- CONFIGURACIÓN DE BLE.SH (THINKPAD ZERO-LATENCY BALANCED) ---
EZA_THEME_YAML = """colourful: true

filekinds:
  normal:
    foreground: "#f0eee6"
  directory:
    foreground: "#6a9bcb"
    is_bold: true
  executable:
    foreground: null
  symlink:
    foreground: "#bcd1ca"
  pipe:
    foreground: "#ebdbbc"
  socket:
    foreground: "#d97757"

filenames:
  README.md:
    filename:
      foreground: "#d97757"
      is_bold: true
    icon:
      color: "#d97757"
  LICENSE:
    filename:
      foreground: "#ebdbbc"
    icon:
      color: "#ebdbbc"
  Makefile:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  .gitignore:
    filename:
      foreground: "#87867f"
    icon:
      color: "#c9585f"
  Dockerfile:
    filename:
      foreground: "#bcd1ca"
    icon:
      color: "#bcd1ca"

extensions:
  py:
    filename:
      foreground: "#ebdbbc"
    icon:
      color: "#ebdbbc"
  ipynb:
    filename:
      foreground: "#ebdbbc"
    icon:
      color: "#ebdbbc"
  md:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  txt:
    filename:
      foreground: "#f0eee6"
    icon:
      color: "#f0eee6"
  pdf:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  json:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  yaml:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  yml:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  toml:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  xml:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  sh:
    filename:
      foreground: "#8ba370"
      is_bold: true
    icon:
      color: "#8ba370"
  bash:
    filename:
      foreground: "#8ba370"
      is_bold: true
    icon:
      color: "#8ba370"
  zsh:
    filename:
      foreground: "#8ba370"
      is_bold: true
    icon:
      color: "#8ba370"
  js:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  jsx:
    filename:
      foreground: "#bcd1ca"
    icon:
      color: "#bcd1ca"
  ts:
    filename:
      foreground: "#6a9bcb"
    icon:
      color: "#6a9bcb"
  tsx:
    filename:
      foreground: "#bcd1ca"
    icon:
      color: "#bcd1ca"
  rs:
    filename:
      foreground: "#d4a27f"
    icon:
      color: "#d4a27f"
  go:
    filename:
      foreground: "#bcd1ca"
    icon:
      color: "#bcd1ca"
  c:
    filename:
      foreground: "#6a9bcb"
    icon:
      color: "#6a9bcb"
  cpp:
    filename:
      foreground: "#6a9bcb"
    icon:
      color: "#6a9bcb"
  h:
    filename:
      foreground: "#f0eee6"
    icon:
      color: "#f0eee6"
  hpp:
    filename:
      foreground: "#f0eee6"
    icon:
      color: "#f0eee6"
  zip:
    filename:
      foreground: "#c9585f"
    icon:
      color: "#c9585f"
  tar:
    filename:
      foreground: "#c9585f"
    icon:
      color: "#c9585f"
  gz:
    filename:
      foreground: "#c9585f"
    icon:
      color: "#c9585f"
  7z:
    filename:
      foreground: "#c9585f"
    icon:
      color: "#c9585f"
  rar:
    filename:
      foreground: "#c9585f"
    icon:
      color: "#c9585f"
  png:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  jpg:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  jpeg:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  gif:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  svg:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  mp4:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
  mkv:
    filename:
      foreground: "#d97757"
    icon:
      color: "#d97757"
"""

VIM_ONEDARK_THEME = """\" Vim color file - Clay Slate
\" Converted & optimized for Vim 9+ with TrueColor (termguicolors)
set background=dark
hi clear
if exists("syntax_on")
  syntax reset
endif
let g:colors_name = "onedark"

let s:bg         = "#1f1e1d"
let s:fg         = "#f0eee6"
let s:comment    = "#87867f"
let s:red        = "#c9585f"
let s:dark_red   = "#de7367"
let s:green      = "#8ba370"
let s:yellow     = "#ebdbbc"
let s:orange     = "#d4a27f"
let s:blue       = "#6a9bcb"
let s:purple     = "#d97757"
let s:cyan       = "#bcd1ca"
let s:cursorline = "#30302e"
let s:selection  = "#4a3b33"
let s:line_nr    = "#6b6a64"
let s:status_bg  = "#262624"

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
call s:HL('Pmenu',        s:fg,         s:cursorline, '')
call s:HL('PmenuSel',     s:bg,         s:blue,       'bold')
call s:HL('PmenuSbar',    '',           s:cursorline, '')
call s:HL('PmenuThumb',   '',           s:comment,    '')
call s:HL('MatchParen',   s:cyan,       s:cursorline, 'bold,underline')
call s:HL('NonText',      s:line_nr,    '',           '')
call s:HL('SpecialKey',   s:line_nr,    '',           '')
call s:HL('ErrorMsg',     s:red,        s:bg,         'bold')
call s:HL('WarningMsg',   s:orange,     s:bg,         '')

call s:HL('Comment',      s:comment,    '',           'italic')
call s:HL('Constant',     s:orange,     '',           '')
call s:HL('String',       s:green,      '',           '')
call s:HL('Character',    s:green,      '',           '')
call s:HL('Number',       s:orange,     '',           '')
call s:HL('Boolean',      s:orange,     '',           'bold')
call s:HL('Float',        s:orange,     '',           '')
call s:HL('Identifier',   s:red,        '',           'none')
call s:HL('Function',     s:blue,       '',           'bold')
call s:HL('Statement',    s:purple,     '',           'none')
call s:HL('Conditional',  s:purple,     '',           'bold')
call s:HL('Repeat',       s:purple,     '',           'bold')
call s:HL('Label',        s:purple,     '',           '')
call s:HL('Operator',     s:cyan,       '',           '')
call s:HL('Keyword',      s:purple,     '',           'bold')
call s:HL('Exception',    s:purple,     '',           '')
call s:HL('PreProc',      s:yellow,     '',           '')
call s:HL('Include',      s:purple,     '',           '')
call s:HL('Define',       s:purple,     '',           '')
call s:HL('Macro',        s:purple,     '',           '')
call s:HL('Type',         s:yellow,     '',           'bold')
call s:HL('StorageClass', s:yellow,     '',           '')
call s:HL('Structure',    s:yellow,     '',           '')
call s:HL('Typedef',      s:yellow,     '',           '')
call s:HL('Special',      s:blue,       '',           '')
call s:HL('Underlined',   s:cyan,       '',           'underline')
call s:HL('Error',        s:red,        s:bg,         'bold')
call s:HL('Todo',         s:purple,     s:bg,         'bold')

call s:HL('pythonBuiltin',           s:cyan,   '', 'none')
call s:HL('pythonBuiltinFunc',       s:cyan,   '', 'bold')
call s:HL('pythonBuiltinType',       s:yellow, '', 'bold')
call s:HL('pythonFunction',          s:blue,   '', 'bold')
call s:HL('pythonClass',             s:yellow, '', 'bold')
call s:HL('pythonClassVar',          s:orange, '', '')
call s:HL('pythonDecorator',         s:orange, '', 'bold')
call s:HL('pythonDecoratorName',     s:orange, '', 'bold')
call s:HL('pythonImport',            s:purple, '', 'bold')
call s:HL('pythonInclude',           s:purple, '', 'bold')
call s:HL('pythonFrom',              s:purple, '', 'bold')
call s:HL('pythonExceptions',        s:red,    '', 'bold')
call s:HL('pythonOperator',          s:purple, '', '')
call s:HL('pythonExtraOperator',     s:cyan,   '', '')
call s:HL('pythonBoolean',           s:orange, '', 'bold')
call s:HL('pythonNone',              s:orange, '', 'bold')
call s:HL('pythonDot',               s:cyan,   '', '')
call s:HL('pythonBytesEscape',       s:cyan,   '', '')
call s:HL('pythonStrFormatting',     s:cyan,   '', '')
call s:HL('pythonDocstring',         s:comment,'', 'italic')
"""

VIMRC_PRO_CONFIG = """\" ~/.vimrc - Clay Slate Configuration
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
set sidescrolloff=8

set tabstop=4
set softtabstop=4
set shiftwidth=4
set expandtab
set autoindent
set smartindent

set ignorecase
set smartcase
set incsearch
set hlsearch

set hidden
set updatetime=250
set backspace=indent,eol,start
set encoding=utf-8
set fileencoding=utf-8

set laststatus=2
set statusline=\\ %f%m%r%h%w\\ [%Y]\\ [ASCII=%b]\\ [HEX=%B]\\ %=\\ Line:%l/%L\\ Col:%c\\ \\ 

" Ctrl+L limpia el resaltado de busqueda (mapear <Esc> rompe las flechas en Vim de terminal)
nnoremap <silent> <C-l> :nohlsearch<CR><C-l>
"""

BLERC_PRO_CONFIG = """_ble_contrib_fzf_base=/usr/share/doc/fzf/examples
ble-import -d integration/fzf-completion
ble-import -d integration/fzf-key-bindings
bleopt exec_errexit_mark=

# --- OPTIMIZACIONES DE RENDIMIENTO DE TECLADO (LATENCIA CERO // THINKPAD CLAY SLATE) ---
bleopt highlight_timeout_sync=0
bleopt highlight_filename=0
bleopt filename_ls_colors=
bleopt complete_auto_complete=0
bleopt complete_auto_history=0
bleopt history_share=0
bleopt history_lazyload=1

# Paleta de resaltado Clay Slate
ble-face -s command_file fg=#6a9bcb
ble-face -s command_alias fg=#8ba370
ble-face -s command_function fg=#8ba370
ble-face -s command_builtin fg=#d97757
ble-face -s syntax_error fg=#ffffff,bg=#c9585f
ble-face -s syntax_comment fg=#87867f
ble-face -s argument_option fg=#d4a27f
ble-face -s auto_complete fg=#87867f
"""

# --- CONFIGURACIÓN DE SHELL BASHRC PRO ---
BASHRC_PRO_CONTENT = """# ==============================================================================
#            ALEXTEC // STUDIO SLATE PRO SHELL ENVIRONMENT (V4.0)
# ==============================================================================

# 1. GUARDIA POSIX PARA SESIONES NO INTERACTIVAS Y PRE-ENGANCHE BLE.SH
[[ $- != *i* ]] && return
[ -f "$HOME/.local/share/blesh/ble.sh" ] && source "$HOME/.local/share/blesh/ble.sh" --noattach

# 2. ESPACIO DE TRABAJO DUAL (WINDOWS /mnt + LINUX NATIVO ext4)
export DEV_WORKSPACE="$HOME/dev"
[ -d "$DEV_WORKSPACE" ] || mkdir -p "$DEV_WORKSPACE"
alias cdev='cd "$DEV_WORKSPACE"'
alias cdw_ext4='cd "$DEV_WORKSPACE"'

# Atajos bimodales rapidos hacia Windows
_winhome() {
    local _u
    _u=$(cmd.exe /c "echo %USERNAME%" 2>/dev/null | tr -d '\\r')
    if [ -n "$_u" ] && [ -d "/mnt/c/Users/$_u" ]; then echo "/mnt/c/Users/$_u"; else echo "/mnt/c"; fi
}
cdw() { cd "$(_winhome)" 2>/dev/null || cd /mnt/c; }
cdd() { cd "$(_winhome)/Downloads" 2>/dev/null || true; }
cdp() { cd "$(_winhome)/Documents/GitHub" 2>/dev/null || true; }
alias opgx='cmd.exe /c start "" "opera" 2>/dev/null || true'
alias mnt='cd /mnt'

# Iniciar por defecto en /mnt si la sesion arranca en $HOME
if [ "$PWD" = "$HOME" ]; then
    cd /mnt 2>/dev/null || true
fi

# 3. EDITOR Y PAGINADOR PRECISOS
if command -v micro >/dev/null 2>&1; then
    export EDITOR="micro"
    export VISUAL="micro"
    alias nano='micro'
fi

# 4. ALIAS MODERNOS EN RUST/GO CON PRESERVACION DE TUBERIAS
if command -v eza >/dev/null 2>&1; then
    alias ls='eza --icons=always --group-directories-first'
    alias ll='eza -la --icons=always --git --group-directories-first'
    alias la='eza -a --icons=always --group-directories-first'
    alias lt='eza --tree --level=2 --icons=always'
    alias tree='eza --tree --icons=always'
fi

if command -v batcat >/dev/null 2>&1; then
    alias cat='batcat --paging=never'
    export BAT_THEME="ansi"
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat --paging=never'
    export BAT_THEME="ansi"
    export MANPAGER="sh -c 'col -bx | bat -l man -p'"
fi

# 5. ATAJOS DE NAVEGACION Y SISTEMA
alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
alias cls='clear'
alias ports='ss -tulpn'
alias myip='ip -br a'
alias update='sudo apt update && sudo apt upgrade -y'

# Atajos de Git
alias gst='git status -sb'
alias gdiff='git diff'
alias glog='git log --oneline --decorate --graph -n 15'
alias lg='lazygit'

# 6. UTILIDADES DE RENDIMIENTO Y RESILIENCIA
clean-ram() {
    echo -n "[*] Sincronizando discos y liberando memoria en WSL... "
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

# 7. INTEGRACION STARSHIP Y ZOXIDE (ORDEN DETERMINISTA Y LATENCIA CERO)
if command -v starship >/dev/null 2>&1; then
    export STARSHIP_LOG="error"
    eval "$(starship init bash)"
fi

if command -v zoxide >/dev/null 2>&1; then
    export _ZO_DOCTOR=0
    eval "$(zoxide init bash)"
fi

# 8. TEMA FZF TURBO Y MAPA CROMATICO NATIVO EZA (~/.config/eza/theme.yml)
unset EZA_COLORS
export FZF_DEFAULT_OPTS="--height 45% --layout=reverse --border --color=bg+:#30302e,bg:#1f1e1d,spinner:#bcd1ca,hl:#c9585f,fg:#f0eee6,header:#d97757,info:#d4a27f,pointer:#8ba370,marker:#8ba370,fg+:#ffffff,prompt:#6a9bcb,hl+:#ebdbbc" 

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

if command -v eza >/dev/null 2>&1; then
    export FZF_ALT_C_OPTS="--exact --preview 'eza --tree --icons -L 2 {} 2>/dev/null' --preview-window=right:50%"
fi
if command -v batcat >/dev/null 2>&1; then
    export FZF_CTRL_T_OPTS="--exact --preview 'batcat --style=numbers --color=always --line-range :300 {} 2>/dev/null || cat {}' --preview-window=right:60%:wrap"
elif command -v bat >/dev/null 2>&1; then
    export FZF_CTRL_T_OPTS="--exact --preview 'bat --style=numbers --color=always --line-range :300 {} 2>/dev/null || cat {}' --preview-window=right:60%:wrap"
fi

# 8a. PORTAPAPELES, OPEN Y VISOR MARKDOWN
# copy / pbcopy : copia stdin o un archivo al portapapeles (UTF-8 correcto en Windows)
# paste / pbpaste : pega el portapapeles en la salida
if command -v clip.exe >/dev/null 2>&1; then
    copy() {
        # ASCII puro: clip.exe directo (rapido). Con tildes/UTF-8: PowerShell con entrada UTF-8.
        local _t; _t=$(mktemp)
        if [ $# -gt 0 ]; then cat -- "$@" > "$_t"; else cat > "$_t"; fi
        if LC_ALL=C grep -q '[^[:print:][:space:]]' "$_t"; then
            powershell.exe -NoProfile -Command '[Console]::InputEncoding=[Text.Encoding]::UTF8; [string]::Join("`n",@($input)) | Set-Clipboard' < "$_t"
        else
            clip.exe < "$_t"
        fi
        rm -f "$_t"
    }
    paste() { powershell.exe -NoProfile -Command "Get-Clipboard -Raw" 2>/dev/null | tr -d '\\r'; }
elif command -v wl-copy >/dev/null 2>&1; then
    copy() { if [ $# -gt 0 ]; then cat -- "$@" | wl-copy; else wl-copy; fi; }
    paste() { wl-paste; }
elif command -v xclip >/dev/null 2>&1; then
    copy() { if [ $# -gt 0 ]; then cat -- "$@" | xclip -selection clipboard; else xclip -selection clipboard; fi; }
    paste() { xclip -selection clipboard -o; }
fi
if declare -F copy >/dev/null 2>&1; then
    alias pbcopy='copy'
    alias pbpaste='paste'
    alias cpwd='pwd | tr -d "\\n" | copy'   # copia la ruta actual
fi

# open : abre archivo/carpeta con el programa predeterminado de Windows (o Linux)
open() {
    local target="${1:-.}"
    if command -v explorer.exe >/dev/null 2>&1 && command -v wslpath >/dev/null 2>&1; then
        if [ -d "$target" ]; then
            ( cd "$target" && explorer.exe . ) 2>/dev/null || true
        else
            cmd.exe /c start "" "$(wslpath -w "$target")" 2>/dev/null || true
        fi
    elif command -v xdg-open >/dev/null 2>&1; then
        xdg-open "$target" >/dev/null 2>&1
    fi
}

# md : visor de Markdown en el terminal (glow). Uso: md README.md
alias md='glow -p'

# 8b. WEATHER, CLOCK Y MATRIX (colores Clay Slate: usan la paleta ANSI del terminal)
alias matrix='cmatrix -b -C yellow -u 7'
alias matrix-fig='cmatrix -b -C magenta -u 7'
alias matrix-sky='cmatrix -b -C blue -u 7'
alias clock='tty-clock -c -C 3 -B -s -b'
alias clock-fig='tty-clock -c -C 5 -B -s -b'
alias clock-sky='tty-clock -c -C 4 -B -s -b'

# Clima rapido: weather [ciudad]   (ej: weather Madrid)
weather() {
    local loc="${1:-}"
    local cols q out
    cols=$(tput cols 2>/dev/null || echo 128)
    q="m1FQ"
    [ "$cols" -lt 126 ] && q="m1nFQ"
    [ "$cols" -lt 65 ] && q="0mQ"

    out=$(curl -s -m 5 "wttr.in/${loc}?${q}" 2>/dev/null)
    if [ -z "$out" ]; then
        echo "[!] No se pudo obtener el clima (sin conexion o wttr.in no responde)." >&2
        return 1
    fi
    printf '%s\\n' "$out" | sed -E \\
        -e 's/([─┌┐└┘├┤┬┴┼│]+)/\\x1b[38;2;217;119;87m\\1\\x1b[0m/g' \\
        -e 's/\\b(Morning|Noon|Evening|Night)\\b/\\x1b[1;38;2;212;162;127m\\1\\x1b[0m/g' \\
        -e 's/\\b([A-Z][a-z]{2} [0-9]{1,2} [A-Z][a-z]{2})\\b/\\x1b[1;38;2;106;155;203m\\1\\x1b[0m/g' \\
        -e 's/\\b(Sunny|Clear|Partly cloudy|Cloudy|Overcast|Patchy rain|Light rain|Moderate rain|Heavy rain|Fog|Mist)\\b/\\x1b[1;38;2;188;209;202m\\1\\x1b[0m/g'
}

# 9. TELEMETRIA FAST BOOT (<15ms)
if [[ -z "$FAST_BOOT" && -z "$TMUX" ]]; then
    export FAST_BOOT=1
    if command -v fastfetch >/dev/null 2>&1; then
        fastfetch
    fi
fi

# 10. ENGANCHE BLE.SH
[[ ${BLE_VERSION-} ]] && ble-attach || true
"""


# --- CLASE DE RESPALDO Y ROLLBACK ---
class BackupEngine:
    def __init__(self, is_dry_run=False):
        self.is_dry_run = is_dry_run
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.backup_dir = Path.home() / ".terminal_pro_backups" / timestamp

    def create_backup(self, files_to_backup):
        if self.is_dry_run:
            print(f"  [DRY-RUN] Se crearia snapshot en: {self.backup_dir}", flush=True)
            for f in files_to_backup:
                print(f"  [DRY-RUN] Snapshot de: {f}", flush=True)
            return True

        self.backup_dir.mkdir(parents=True, exist_ok=True)
        manifest = []
        for src in files_to_backup:
            src_path = Path(src)
            if src_path.exists():
                tag = hashlib.md5(str(src_path).encode("utf-8")).hexdigest()[:8]
                dst = self.backup_dir / f"{tag}_{src_path.name}"
                shutil.copy2(src_path, dst)
                manifest.append({"src": str(src_path), "backup": str(dst)})
                print(f"  [BACKUP] {src_path.name} respaldado en snapshot.", flush=True)

        with open(self.backup_dir / "manifest.json", "w", encoding="utf-8") as mf:
            json.dump(manifest, mf, indent=2)
        print(f"  [OK] Snapshot de seguridad guardado en: {self.backup_dir}", flush=True)
        self._keep_originals(files_to_backup)
        return True

    def _keep_originals(self, files_to_backup):
        """Conserva el estado ORIGINAL (previo a la primera instalacion) para poder volver con --rollback-original."""
        orig_dir = self.backup_dir.parent / "_original"
        manifest_path = orig_dir / "manifest.json"
        orig_manifest = []
        if manifest_path.exists():
            with open(manifest_path, "r", encoding="utf-8") as mf:
                orig_manifest = json.load(mf)
        known = {m["src"] for m in orig_manifest}
        changed = False
        for src in files_to_backup:
            src_path = Path(src)
            if str(src_path) in known:
                continue
            orig_dir.mkdir(parents=True, exist_ok=True)
            if src_path.exists():
                tag = hashlib.md5(str(src_path).encode("utf-8")).hexdigest()[:8]
                dst = orig_dir / f"{tag}_{src_path.name}"
                shutil.copy2(src_path, dst)
                orig_manifest.append({"src": str(src_path), "backup": str(dst)})
            else:
                orig_manifest.append({"src": str(src_path), "backup": None})
            changed = True
        if changed:
            with open(manifest_path, "w", encoding="utf-8") as mf:
                json.dump(orig_manifest, mf, indent=2)

    @staticmethod
    def rollback_original():
        manifest_file = Path.home() / ".terminal_pro_backups" / "_original" / "manifest.json"
        if not manifest_file.exists():
            print("[!] No hay estado original guardado en este entorno.")
            return False
        with open(manifest_file, "r", encoding="utf-8") as mf:
            manifest = json.load(mf)
        print("\n[*] Restaurando el estado ORIGINAL previo a la primera instalacion...")
        for item in manifest:
            src = Path(item["src"])
            if item["backup"] is None:
                if src.exists():
                    src.unlink()
                    print(f"  [REMOVE] {src.name} eliminado (no existia antes).")
            elif Path(item["backup"]).exists():
                src.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item["backup"], src)
                print(f"  [RESTORE] {src.name} restaurado.")
        print("\n🚀 Estado original restaurado.")
        return True

    @staticmethod
    def rollback_latest():
        base_dir = Path.home() / ".terminal_pro_backups"
        if not base_dir.exists():
            print("[!] No se encontraron snapshots de respaldo previos en este entorno.")
            return False

        snapshots = sorted([d for d in base_dir.iterdir() if d.is_dir() and d.name != "_original"], reverse=True)
        if not snapshots:
            print("[!] No hay snapshots validos para restaurar.")
            return False

        latest = snapshots[0]
        manifest_file = latest / "manifest.json"
        if not manifest_file.exists():
            print(f"[!] Snapshot corrupto o incompleto en {latest}.")
            return False

        with open(manifest_file, "r", encoding="utf-8") as mf:
            manifest = json.load(mf)

        print(f"\n[*] Restaurando snapshot previo: {latest.name}...")
        for item in manifest:
            src = Path(item["src"])
            if not item.get("backup"):
                continue
            bkp = Path(item["backup"])
            if bkp.exists():
                shutil.copy2(bkp, src)
                print(f"  [RESTORE] {src.name} restaurado con exito.")
        print("\n🚀 Rollback completado con exito. Tu entorno anterior ha sido restaurado.")
        return True


# --- CLASE DE GESTIÓN DE WINDOWS TERMINAL ---
class WindowsTerminalManager:
    @staticmethod
    def get_settings_path():
        candidates = [
            os.path.expandvars(r"%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json"),
            os.path.expandvars(r"%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminalPreview_8wekyb3d8bbwe\LocalState\settings.json"),
            os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows Terminal\settings.json"),
        ]
        for c in candidates:
            if os.path.exists(c):
                return c
        return None

    @staticmethod
    def parse_jsonc(content):
        def remove_comments(match):
            if match.group(1):
                return match.group(1)
            return ""
        pattern = re.compile(r'("(?:\\.|[^"\\])*")|//[^\r\n]*|/\*[\s\S]*?\*/')
        clean = pattern.sub(remove_comments, content)
        clean = re.sub(r',\s*([\]}])', r'\1', clean)
        return json.loads(clean)

    @staticmethod
    def configure_profile(settings_path, use_acrylic=True, is_dry_run=False, distro="Ubuntu"):
        if not settings_path or not os.path.exists(settings_path):
            print("  [!] settings.json de Windows Terminal no encontrado.")
            return False

        with open(settings_path, "r", encoding="utf-8-sig") as f:
            content = f.read()

        try:
            data = WindowsTerminalManager.parse_jsonc(content)
        except Exception as e:
            print(f"  [!] Error parseando settings.json: {e}")
            return False

        # 1. Inyectar esquema Clay Slate
        schemes = data.setdefault("schemes", [])
        schemes = [s for s in schemes if s.get("name") not in (THEME_PALETTE["name"], "One Dark Pro Vivid")]
        schemes.append(THEME_PALETTE)
        data["schemes"] = schemes
        data["initialCols"] = 126
        data["initialRows"] = 30

        # 2. Gestionar perfil nativo Ubuntu
        profiles = data.setdefault("profiles", {})
        plist = profiles.setdefault("list", []) if isinstance(profiles, dict) else profiles

        ubuntu_profile = None
        for p in plist:
            if str(p.get("name", "")).lower().startswith("ubuntu"):
                ubuntu_profile = p
                break

        if not ubuntu_profile:
            ubuntu_profile = {
                "name": "Ubuntu",
                "commandline": f"wsl.exe -d {distro}",
                "startingDirectory": f"//wsl.localhost/{distro}/mnt",
                "colorScheme": THEME_PALETTE["name"],
                "font": {
                    "face": "JetBrainsMono NF",
                    "size": 11.0,
                    "features": {"calt": 1}
                },
                "cursorShape": "filledBox",
                "cursorColor": "#d97757",
                "opacity": 92 if use_acrylic else 100,
                "useAcrylic": use_acrylic,
                "tabTitle": "STATION // PRO_OS",
                "suppressApplicationTitle": True,
                "hidden": False,
                "backgroundImage": None
            }
            plist.append(ubuntu_profile)
            print("  [OK] Perfil 'Ubuntu' configurado.")
        else:
            ubuntu_profile["colorScheme"] = THEME_PALETTE["name"]
            ubuntu_profile["useAcrylic"] = use_acrylic
            ubuntu_profile["opacity"] = 92 if use_acrylic else 100
            ubuntu_profile["startingDirectory"] = f"//wsl.localhost/{distro}/mnt"
            ubuntu_profile["cursorColor"] = "#d97757"
            ubuntu_profile["cursorShape"] = "filledBox"
            ubuntu_profile["tabTitle"] = "STATION // PRO_OS"
            ubuntu_profile["suppressApplicationTitle"] = True
            ubuntu_profile["backgroundImage"] = None
            ubuntu_profile["font"] = {
                "face": "JetBrainsMono NF",
                "size": 11.0,
                "features": {"calt": 1}
            }
            for k in ["backgroundImageAlignment", "backgroundImageOpacity", "backgroundImageStretchMode", "icon"]:
                ubuntu_profile.pop(k, None)
            print("  [OK] Perfil nativo 'Ubuntu' actualizado con Clay Slate.")

        # Limpiar cualquier perfil paralelo residual 'Ubuntu Pro // Studio'
        plist[:] = [p for p in plist if p.get("name") != "Ubuntu Pro // Studio" and p.get("guid") != "{5a20d41e-355b-478a-a71a-283995874492}"]

        # 3. Establecer perfil nativo como predeterminado
        target_guid = ubuntu_profile.get("guid")
        if target_guid:
            data["defaultProfile"] = target_guid
            print(f"  [OK] 'Ubuntu' ({target_guid}) establecido como perfil predeterminado.")

        if is_dry_run:
            print("  [DRY-RUN] Modificaciones en Windows Terminal simuladas con exito.")
            return True

        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("  [OK] Archivo settings.json guardado correctamente.")
        return True


# --- GESTOR DEL ENTORNO LINUX / WSL ---
class LinuxEnvironmentManager:
    @staticmethod
    def deploy_user_configs(is_dry_run=False):
        home = Path.home()
        config_dir = home / ".config"

        files_to_backup = [
            home / ".bashrc",
            home / ".blerc",
            config_dir / "starship.toml",
            config_dir / "fastfetch" / "config.jsonc",
            home / ".vimrc",
            home / ".vim" / "colors" / "onedark.vim",
            config_dir / "eza" / "theme.yml",
        ]

        # Backup previo
        backup_engine = BackupEngine(is_dry_run=is_dry_run)
        backup_engine.create_backup(files_to_backup)

        if is_dry_run:
            print("  [DRY-RUN] Se desplegarian configs en ~/.bashrc, ~/.blerc, starship y fastfetch.")
            return True

        # 1. Starship
        config_dir.mkdir(parents=True, exist_ok=True)
        with open(config_dir / "starship.toml", "w", encoding="utf-8", newline="\n") as f:
            f.write(STARSHIP_PRO_CONFIG)
        print("  [OK] ~/.config/starship.toml (Clay Slate) desplegado.")

        # 2. Fastfetch
        ff_dir = config_dir / "fastfetch"
        ff_dir.mkdir(parents=True, exist_ok=True)
        with open(ff_dir / "config.jsonc", "w", encoding="utf-8", newline="\n") as f:
            json.dump(FASTFETCH_CONFIG_PRO, f, indent=2)
        with open(ff_dir / "pro_ascii.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(FASTFETCH_ASCII_PRO)
        print("  [OK] ~/.config/fastfetch (Minimalist Pro) desplegado.")

        # 3. ble.sh (.blerc)
        with open(home / ".blerc", "w", encoding="utf-8", newline="\n") as f:
            f.write(BLERC_PRO_CONFIG)
        print("  [OK] ~/.blerc (ThinkPad Zero-Latency) desplegado.")

        # 4. .bashrc (Reemplazo limpio de bloque terminal)
        bashrc_path = home / ".bashrc"
        existing_bashrc = ""
        if bashrc_path.exists():
            with open(bashrc_path, "r", encoding="utf-8", errors="ignore") as f:
                existing_bashrc = f.read().replace("\r\n", "\n")

        # Limpiar bloques anteriores de Cyberpunk o Pro si existieran
        markers = [
            "# --- CYBERPUNK CONFIG ---",
            "# ==============================================================================\n#            ALEXTEC // STUDIO SLATE PRO",
            "# ==============================================================================\n#            CLAUDE CLAY // TERMINAL PROVISIONER SHELL ENVIRONMENT",
            "# ==============================================================================\n#            CLAUDE CLAY SHELL ENVIRONMENT",
        ]
        end_marker = "# --- END STUDIO PRO CONFIG ---"
        clean_content = existing_bashrc
        tail_content = ""
        if end_marker in clean_content:
            head_part, _, tail_content = clean_content.partition(end_marker)
            clean_content = head_part
            tail_content = tail_content.strip()
        for m in markers:
            if m in clean_content:
                clean_content = clean_content.split(m)[0].rstrip()

        # Inyectar bloque Pro limpio (con marcador final para conservar lo que el usuario anada despues)
        updated_bashrc = clean_content.rstrip() + "\n\n" + BASHRC_PRO_CONTENT.strip() + "\n" + end_marker + "\n"
        if tail_content:
            updated_bashrc += "\n" + tail_content + "\n"
        with open(bashrc_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(updated_bashrc)
        print("  [OK] ~/.bashrc actualizado con entorno Studio Pro (Clay Slate).")
        # 5. Vim (Clay Slate)
        vim_dir = home / ".vim" / "colors"
        vim_dir.mkdir(parents=True, exist_ok=True)
        with open(vim_dir / "onedark.vim", "w", encoding="utf-8", newline="\n") as f:
            f.write(VIM_ONEDARK_THEME)
        with open(home / ".vimrc", "w", encoding="utf-8", newline="\n") as f:
            f.write(VIMRC_PRO_CONFIG)
        print("  [OK] ~/.vimrc y tema onedark.vim desplegados.")
        # 6. eza Theme (Clay Slate)
        eza_dir = config_dir / "eza"
        eza_dir.mkdir(parents=True, exist_ok=True)
        with open(eza_dir / "theme.yml", "w", encoding="utf-8", newline="\n") as f:
            f.write(EZA_THEME_YAML)
        print("  [OK] ~/.config/eza/theme.yml desplegado.")
        return True

    @staticmethod
    def _root_prefix():
        """Prefijo para ejecutar como root: [] si ya lo somos, sudo -n si no pide clave,
        sudo interactivo si hay terminal. None si no es posible."""
        if os.geteuid() == 0:
            return []
        if shutil.which("sudo") is None:
            return None
        if subprocess.run(["sudo", "-n", "true"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0:
            return ["sudo"]
        if sys.stdin.isatty():
            return ["sudo"]
        return None

    @staticmethod
    def ensure_packages(is_dry_run=False):
        print("\n[*] Verificando paquetes esenciales en Linux / WSL...", flush=True)
        has_bat = shutil.which("batcat") or shutil.which("bat")
        has_fd = shutil.which("fdfind") or shutil.which("fd")
        missing = []
        for cmd, apt_pkg in [("curl", "curl"), ("wget", "wget"), ("git", "git"), ("fzf", "fzf"),
                             ("zoxide", "zoxide"), ("btop", "btop"), ("rg", "ripgrep"), ("micro", "micro"),
                             ("tty-clock", "tty-clock"), ("cmatrix", "cmatrix"), ("vim", "vim")]:
            if not shutil.which(cmd):
                missing.append(apt_pkg)
        if not has_bat:
            missing.append("bat")
        if not has_fd:
            missing.append("fd-find")
        extra = [t for t in ("eza", "starship", "fastfetch", "glow") if not shutil.which(t)]

        if not missing and not extra:
            print("  [OK] Todos los paquetes esenciales ya estan instalados.", flush=True)
            return True

        if is_dry_run:
            print(f"  [DRY-RUN] Se instalarian: {missing + extra}", flush=True)
            return True

        if shutil.which("apt-get") is None:
            print("  [!] Aviso: sin apt-get (distro no Debian/Ubuntu). Instala a mano: " + ", ".join(missing + extra), flush=True)
            return False

        root = LinuxEnvironmentManager._root_prefix()
        if root is None:
            print("  [!] Aviso: se necesitan permisos de root para instalar: " + ", ".join(missing + extra), flush=True)
            print("      Ejecuta: sudo python3 setup_terminal_pro.py --packages-only", flush=True)
            return False

        env = dict(os.environ, DEBIAN_FRONTEND="noninteractive")
        print(f"  [*] Instalando paquetes faltantes: {missing + extra}...", flush=True)
        subprocess.run(root + ["apt-get", "update", "-y"], check=False, env=env)
        failed = []
        if missing:
            if subprocess.run(root + ["apt-get", "install", "-y"] + missing, check=False, env=env).returncode != 0:
                for pkg in missing:
                    if subprocess.run(root + ["apt-get", "install", "-y", pkg], check=False, env=env).returncode != 0:
                        failed.append(pkg)

        # eza / fastfetch: repositorio de la distro, con alternativa oficial si no existe
        if "eza" in extra and subprocess.run(root + ["apt-get", "install", "-y", "eza"], check=False, env=env).returncode != 0:
            eza_script = (
                "set -e; mkdir -p /etc/apt/keyrings; "
                "wget -qO- https://raw.githubusercontent.com/eza-community/eza/main/deb.asc | gpg --dearmor --yes -o /etc/apt/keyrings/gierens.gpg; "
                "echo 'deb [signed-by=/etc/apt/keyrings/gierens.gpg] http://deb.gierens.de stable main' > /etc/apt/sources.list.d/gierens.list; "
                "apt-get update -y; apt-get install -y eza"
            )
            if subprocess.run(root + ["bash", "-c", eza_script], check=False, env=env).returncode != 0:
                failed.append("eza")
        if "fastfetch" in extra and subprocess.run(root + ["apt-get", "install", "-y", "fastfetch"], check=False, env=env).returncode != 0:
            ff_script = (
                "set -e; ARCH=$(dpkg --print-architecture); TMP=$(mktemp /tmp/fastfetch_XXXXXX.deb); "
                "curl -fsSL \"https://github.com/fastfetch-cli/fastfetch/releases/latest/download/fastfetch-linux-${ARCH}.deb\" -o \"$TMP\"; "
                "dpkg -i \"$TMP\" || apt-get install -f -y; rm -f \"$TMP\""
            )
            if subprocess.run(root + ["bash", "-c", ff_script], check=False, env=env).returncode != 0:
                failed.append("fastfetch")
        if "glow" in extra and subprocess.run(root + ["apt-get", "install", "-y", "glow"], check=False, env=env).returncode != 0:
            glow_script = (
                "set -e; mkdir -p /etc/apt/keyrings; "
                "curl -fsSL https://repo.charm.sh/apt/gpg.key | gpg --dearmor --yes -o /etc/apt/keyrings/charm.gpg; "
                "echo 'deb [signed-by=/etc/apt/keyrings/charm.gpg] https://repo.charm.sh/apt/ * *' > /etc/apt/sources.list.d/charm.list; "
                "apt-get update -y; apt-get install -y glow"
            )
            if subprocess.run(root + ["bash", "-c", glow_script], check=False, env=env).returncode != 0:
                failed.append("glow")
        if "starship" in extra:
            st_script = "curl -fsSL https://starship.rs/install.sh | sh -s -- -y -b /usr/local/bin"
            if subprocess.run(root + ["bash", "-c", st_script], check=False, env=env).returncode != 0:
                failed.append("starship")

        if failed:
            print(f"  [!] No se pudieron instalar: {', '.join(failed)}", flush=True)
            return False
        print("  [OK] Paquetes instalados.", flush=True)
        return True

    @staticmethod
    def ensure_blesh(is_dry_run=False):
        """Instala ble.sh en el usuario si falta (lo usan ~/.blerc y el bloque del .bashrc)."""
        target = Path.home() / ".local" / "share" / "blesh"
        if (target / "ble.sh").exists():
            return True
        if is_dry_run:
            print(f"  [DRY-RUN] Se instalaria ble.sh en {target}", flush=True)
            return True
        print("  [*] Instalando ble.sh...", flush=True)
        script = (
            'set -e; T=$(mktemp -d); cd "$T"; '
            "curl -fsSL https://github.com/akinomyoga/ble.sh/releases/download/nightly/ble-nightly.tar.xz | tar xJf -; "
            f'mkdir -p "{target}"; cp -rf ble-nightly/* "{target}/"; cd /; rm -rf "$T"'
        )
        ok = subprocess.run(["bash", "-c", script], check=False).returncode == 0
        print("  [OK] ble.sh instalado." if ok else "  [!] Aviso: no se pudo instalar ble.sh.", flush=True)
        return ok


# --- DETECCION DE DISTRO WSL ---
def _detect_ubuntu_distro(default="Ubuntu"):
    try:
        res = subprocess.run(["wsl", "-l", "-q"], capture_output=True, timeout=10)
        raw = res.stdout
        decoded = raw.decode("utf-16le", errors="ignore") if b"\x00" in raw else raw.decode("utf-8", errors="ignore")
        for d in (x.strip().strip("\ufeff") for x in decoded.splitlines()):
            if "ubuntu" in d.lower():
                return d
    except Exception:
        pass
    return default


def _windows_to_wsl_path(win_path, distro=None):
    if distro:
        try:
            res = subprocess.run(["wsl.exe", "-d", distro, "wslpath", "-a", win_path.replace("\\", "/")],
                                 capture_output=True, timeout=15)
            out = res.stdout.decode("utf-8", errors="ignore").strip()
            if res.returncode == 0 and out.startswith("/"):
                return out
        except Exception:
            pass
    drive, rest = os.path.splitdrive(win_path)
    if drive:
        return "/mnt/" + drive[0].lower() + rest.replace("\\", "/")
    return win_path.replace("\\", "/")


# --- INSTALACIÓN PRINCIPAL ---
def install_windows(use_acrylic=True, is_dry_run=False):
    print("\n" + "="*70)
    print(" [1/2] CONFIGURANDO WINDOWS TERMINAL // CLAY SLATE")
    print("="*70)

    distro = _detect_ubuntu_distro()
    wt_settings = WindowsTerminalManager.get_settings_path()
    if wt_settings:
        backup_engine = BackupEngine(is_dry_run=is_dry_run)
        backup_engine.create_backup([wt_settings])
        WindowsTerminalManager.configure_profile(wt_settings, use_acrylic=use_acrylic, is_dry_run=is_dry_run, distro=distro)
    else:
        print("  [!] No se encontro settings.json de Windows Terminal.")

    print("\n" + "="*70)
    print(" [2/2] DESPLEGANDO ENTORNO DENTRO DE WSL (UBUNTU)")
    print("="*70)

    if not is_dry_run:
        script_path_linux = _windows_to_wsl_path(os.path.abspath(__file__), distro)

        # Paquetes como root (wsl -u root no pide contrasena)
        print(f"  [*] Instalando paquetes del sistema en WSL como root ({distro})...")
        subprocess.run(["wsl.exe", "-d", distro, "-u", "root", "python3", script_path_linux, "--packages-only"], check=False)

        print(f"  [*] Invocando aprovisionamiento en WSL ({script_path_linux})...")
        cmd = ["wsl.exe", "-d", distro, "python3", script_path_linux, "--wsl", "--skip-packages"]
        res = subprocess.run(cmd, check=False)
        if res.returncode != 0:
            print(f"\n[!] El aprovisionamiento dentro de WSL fallo (codigo {res.returncode}). Revisa los mensajes anteriores.")
            return False

    print("\n🚀 ¡Instalacion Studio Pro (Clay Slate) completada!")
    print("   1. Windows Terminal ha configurado el perfil nativo 'Ubuntu' con la paleta Clay Slate.")
    print("   2. Limpieza de perfiles redundantes aplicada (sin advertencias en la UI).")
    print("   3. Si deseas revertir cambios en cualquier momento: python setup_terminal_pro.py --rollback\n")
    return True


def install_linux_wsl(is_dry_run=False, skip_packages=False):
    print("\n" + "="*70)
    print(" APROVISIONANDO ENTORNO STUDIO PRO EN LINUX / WSL")
    print("="*70)
    if not skip_packages:
        LinuxEnvironmentManager.ensure_packages(is_dry_run=is_dry_run)
    LinuxEnvironmentManager.ensure_blesh(is_dry_run=is_dry_run)
    LinuxEnvironmentManager.deploy_user_configs(is_dry_run=is_dry_run)
    print("\n🚀 Entorno Studio Pro (Clay Slate) configurado con exito en Linux / WSL.")


def main():
    print("=" * 70)
    print(f"  ALEXTEC // STUDIO PRO TERMINAL SETUP (v{SCRIPT_VERSION})")
    print("=" * 70)

    for flag, func in (("--rollback-original", BackupEngine.rollback_original), ("--rollback", BackupEngine.rollback_latest)):
        if flag in sys.argv:
            ok = func()
            if IS_WINDOWS:
                # Los backups de ~/.bashrc, starship, etc. viven dentro de WSL: revertirlos tambien alli
                distro = _detect_ubuntu_distro()
                script_path_linux = _windows_to_wsl_path(os.path.abspath(__file__), distro)
                print(f"\n[*] Revirtiendo tambien la configuracion dentro de WSL ({distro})...")
                res = subprocess.run(["wsl.exe", "-d", distro, "python3", script_path_linux, flag], check=False)
                ok = ok and res.returncode == 0
            sys.exit(0 if ok else 1)

    if "--packages-only" in sys.argv:
        if IS_WINDOWS:
            print("[!] --packages-only solo se usa dentro de Linux / WSL.")
            sys.exit(1)
        sys.exit(0 if LinuxEnvironmentManager.ensure_packages(is_dry_run="--dry-run" in sys.argv) else 1)

    is_dry_run = "--dry-run" in sys.argv
    use_solid = "--solid" in sys.argv
    use_acrylic = not use_solid

    if is_dry_run:
        print("\n[*] MODO SIMULACION ACTIVO (--dry-run). Ningun archivo sera modificado.\n")

    skip_packages = "--skip-packages" in sys.argv
    if IS_WINDOWS:
        # En Windows --wsl/--linux no tienen sentido localmente: siempre se aprovisiona via WSL
        ok = install_windows(use_acrylic=use_acrylic, is_dry_run=is_dry_run)
        sys.exit(0 if ok else 1)
    install_linux_wsl(is_dry_run=is_dry_run, skip_packages=skip_packages)


if __name__ == "__main__":
    main()
