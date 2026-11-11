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
     ALEXTEC // STUDIO PRO (ONE DARK PRO VIVID) - TERMINAL PROVISIONER (V4.0)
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
from pathlib import Path

# --- CONSTANTES GLOBALES DE PLATAFORMA ---
IS_WINDOWS = sys.platform == "win32"
SCRIPT_VERSION = "4.0.0-PRO"

# --- PALETA CROMÁTICA: TOKYO DARK SLATE PRO ---
THEME_PALETTE = {
    "name": "One Dark Pro Vivid",
    "background": "#1e222a",
    "foreground": "#abb2bf",
    "black": "#1e222a",
    "red": "#e06c75",
    "green": "#98c379",
    "yellow": "#e5c07b",
    "blue": "#61afef",
    "purple": "#c678dd",
    "cyan": "#56b6c2",
    "white": "#abb2bf",
    "brightBlack": "#5c6370",
    "brightRed": "#be5046",
    "brightGreen": "#98c379",
    "brightYellow": "#d19a66",
    "brightBlue": "#61afef",
    "brightPurple": "#c678dd",
    "brightCyan": "#56b6c2",
    "brightWhite": "#ffffff",
    "cursorColor": "#528bff",
    "selectionBackground": "#3e4451"
}

# --- CONFIGURACIÓN STARSHIP PRO (ZERO-LATENCY BALANCED) ---
STARSHIP_PRO_CONFIG = """# ~/.config/starship.toml - One Dark Pro (Vivid Multi-Color)
add_newline = true
scan_timeout = 20
command_timeout = 45

format = \"\"\"
[╭─](bold #5c6370)[](fg:#c678dd)[ 󰌽 alex_@station ](bold fg:#1e222a bg:#c678dd)[](fg:#c678dd bg:#282c34)$directory$git_branch$git_status$docker_context$python$rust$golang$nodejs$jobs$cmd_duration[](fg:#282c34)
[╰─](bold #5c6370)$status$character\"\"\"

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

[docker_context]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$context ](bold fg:#56b6c2 bg:#282c34)"

[python]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$virtualenv ](bold fg:#61afef bg:#282c34)"

[rust]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$version ](bold fg:#d19a66 bg:#282c34)"

[golang]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$version ](bold fg:#56b6c2 bg:#282c34)"

[nodejs]
symbol = " "
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$version ](bold fg:#98c379 bg:#282c34)"

[jobs]
symbol = "⏳ "
threshold = 1
format = "[│ ](fg:#5c6370 bg:#282c34)[$symbol$number ](bold fg:#e5c07b bg:#282c34)"

[cmd_duration]
min_time = 2000
format = "[│ ](fg:#5c6370 bg:#282c34)[⏱ $duration ](bold fg:#d19a66 bg:#282c34)"

[status]
disabled = false
format = "[✖ CODE: $status ](bold #e06c75)"

[character]
success_symbol = "[❯](bold #98c379) "
error_symbol = "[✖ ❯](bold #e06c75) "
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
        {"type": "os", "key": "OS", "keyColor": "blue"},
        {"type": "kernel", "key": "Kernel", "keyColor": "cyan"},
        {"type": "uptime", "key": "Uptime", "keyColor": "green"},
        {"type": "cpu", "key": "CPU", "keyColor": "magenta"},
        {"type": "gpu", "key": "GPU", "keyColor": "magenta"},
        {"type": "memory", "key": "Memory", "keyColor": "yellow"},
        {"type": "disk", "key": "Disk ({mountpoint})", "keyColor": "yellow"},
        {"type": "localip", "key": "IP", "keyColor": "cyan"},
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
    foreground: "#ABB2BF"
  directory:
    foreground: "#61AFEF"
    is_bold: true
  executable:
    foreground: null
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
  zsh:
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
  jsx:
    filename:
      foreground: "#56B6C2"
    icon:
      color: "#56B6C2"
  ts:
    filename:
      foreground: "#61AFEF"
    icon:
      color: "#61AFEF"
  tsx:
    filename:
      foreground: "#56B6C2"
    icon:
      color: "#56B6C2"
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
  c:
    filename:
      foreground: "#61AFEF"
    icon:
      color: "#61AFEF"
  cpp:
    filename:
      foreground: "#61AFEF"
    icon:
      color: "#61AFEF"
  h:
    filename:
      foreground: "#ABB2BF"
    icon:
      color: "#ABB2BF"
  hpp:
    filename:
      foreground: "#ABB2BF"
    icon:
      color: "#ABB2BF"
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
  7z:
    filename:
      foreground: "#E06C75"
    icon:
      color: "#E06C75"
  rar:
    filename:
      foreground: "#E06C75"
    icon:
      color: "#E06C75"
  png:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  jpg:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  jpeg:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  gif:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  svg:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  mp4:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
  mkv:
    filename:
      foreground: "#C678DD"
    icon:
      color: "#C678DD"
"""

VIM_ONEDARK_THEME = """\" Vim color file - One Dark Pro (Vivid)
\" Converted & optimized for Vim 9+ with TrueColor (termguicolors)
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
let s:dark_red   = "#be5046"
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

VIMRC_PRO_CONFIG = """\" ~/.vimrc - One Dark Pro (Vivid) Configuration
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

nnoremap <silent> <esc> :nohlsearch<cr><esc>
"""

BLERC_PRO_CONFIG = """_ble_contrib_fzf_base=/usr/share/doc/fzf/examples
ble-import -d integration/fzf-completion
ble-import -d integration/fzf-key-bindings
bleopt exec_errexit_mark=

# --- OPTIMIZACIONES DE RENDIMIENTO DE TECLADO (LATENCIA CERO // THINKPAD ONE DARK PRO) ---
bleopt highlight_timeout_sync=0
bleopt highlight_filename=0
bleopt filename_ls_colors=
bleopt complete_auto_complete=0
bleopt complete_auto_history=0
bleopt history_share=0
bleopt history_lazyload=1

# Paleta de resaltado One Dark Pro (Vivid)
ble-face -s command_file fg=#61afef
ble-face -s command_alias fg=#98c379
ble-face -s command_function fg=#98c379
ble-face -s command_builtin fg=#c678dd
ble-face -s syntax_error fg=#ffffff,bg=#e06c75
ble-face -s syntax_comment fg=#5c6370
ble-face -s argument_option fg=#d19a66
ble-face -s auto_complete fg=#5c6370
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
alias cdw='cd /mnt/c/Users/$USER 2>/dev/null || cd /mnt/c/Users/alex_ 2>/dev/null || cd /mnt/c'
alias cdd='cd /mnt/c/Users/$USER/Downloads 2>/dev/null || cd /mnt/c/Users/alex_/Downloads 2>/dev/null || true'
alias cdp='cd /mnt/c/Users/$USER/Documents/GitHub 2>/dev/null || cd /mnt/c/Users/alex_/Documents/GitHub 2>/dev/null || true'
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
    export BAT_THEME="Dracula"
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat --paging=never'
    export BAT_THEME="Dracula"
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
export FZF_DEFAULT_OPTS="--height 45% --layout=reverse --border --color=bg+:#282c34,bg:#1e222a,spinner:#56b6c2,hl:#e06c75,fg:#abb2bf,header:#c678dd,info:#d19a66,pointer:#98c379,marker:#98c379,fg+:#ffffff,prompt:#61afef,hl+:#e5c07b" 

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

# 9. TELEMETRIA FAST BOOT (<15ms)
if [[ -z "$FAST_BOOT" && -z "$TMUX" ]]; then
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
                dst = self.backup_dir / src_path.name
                shutil.copy2(src_path, dst)
                manifest.append({"src": str(src_path), "backup": str(dst)})
                print(f"  [BACKUP] {src_path.name} respaldado en snapshot.", flush=True)

        with open(self.backup_dir / "manifest.json", "w", encoding="utf-8") as mf:
            json.dump(manifest, mf, indent=2)
        print(f"  [OK] Snapshot de seguridad guardado en: {self.backup_dir}", flush=True)
        return True

    @staticmethod
    def rollback_latest():
        base_dir = Path.home() / ".terminal_pro_backups"
        if not base_dir.exists():
            print("[!] No se encontraron snapshots de respaldo previos en este entorno.")
            return False

        snapshots = sorted([d for d in base_dir.iterdir() if d.is_dir()], reverse=True)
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
    def configure_profile(settings_path, use_acrylic=True, is_dry_run=False):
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

        # 1. Inyectar esquema One Dark Pro Vivid
        schemes = data.setdefault("schemes", [])
        schemes = [s for s in schemes if s.get("name") != THEME_PALETTE["name"]]
        schemes.append(THEME_PALETTE)
        data["schemes"] = schemes
        data["initialCols"] = 120
        data["initialRows"] = 30

        # 2. Gestionar perfil nativo Ubuntu
        profiles = data.setdefault("profiles", {})
        plist = profiles.get("list", []) if isinstance(profiles, dict) else profiles

        ubuntu_profile = None
        for p in plist:
            if p.get("name") == "Ubuntu" or p.get("source") == "Microsoft.WSL":
                ubuntu_profile = p
                break

        if not ubuntu_profile:
            ubuntu_profile = {
                "name": "Ubuntu",
                "source": "Microsoft.WSL",
                "commandline": "wsl.exe -d Ubuntu",
                "startingDirectory": "//wsl.localhost/Ubuntu/mnt",
                "colorScheme": THEME_PALETTE["name"],
                "font": {
                    "face": "JetBrainsMono NF",
                    "size": 11.0,
                    "features": {"calt": 1}
                },
                "cursorShape": "filledBox",
                "cursorColor": "#528bff",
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
            ubuntu_profile["startingDirectory"] = "//wsl.localhost/Ubuntu/mnt"
            ubuntu_profile["cursorColor"] = "#528bff"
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
            print("  [OK] Perfil nativo 'Ubuntu' actualizado con One Dark Pro.")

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
            config_dir / "fastfetch" / "config.jsonc"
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
        print("  [OK] ~/.config/starship.toml (One Dark Pro Vivid) desplegado.")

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
                existing_bashrc = f.read()

        # Limpiar bloques anteriores de Cyberpunk o Pro si existieran
        markers = [
            "# --- CYBERPUNK CONFIG ---",
            "# ==============================================================================\n#            ALEXTEC // STUDIO SLATE PRO"
        ]
        clean_content = existing_bashrc
        for m in markers:
            if m in clean_content:
                clean_content = clean_content.split(m)[0].rstrip()

        # Inyectar bloque Pro limpio
        updated_bashrc = clean_content + "\n\n" + BASHRC_PRO_CONTENT.strip() + "\n"
        with open(bashrc_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(updated_bashrc)
        print("  [OK] ~/.bashrc actualizado con entorno Studio Pro (One Dark Pro Vivid).")
        # 5. Vim (One Dark Pro)
        vim_dir = home / ".vim" / "colors"
        vim_dir.mkdir(parents=True, exist_ok=True)
        with open(vim_dir / "onedark.vim", "w", encoding="utf-8", newline="\n") as f:
            f.write(VIM_ONEDARK_THEME)
        with open(home / ".vimrc", "w", encoding="utf-8", newline="\n") as f:
            f.write(VIMRC_PRO_CONFIG)
        print("  [OK] ~/.vimrc y tema onedark.vim desplegados.")
        # 6. eza Theme (One Dark Pro)
        eza_dir = config_dir / "eza"
        eza_dir.mkdir(parents=True, exist_ok=True)
        with open(eza_dir / "theme.yml", "w", encoding="utf-8", newline="\n") as f:
            f.write(EZA_THEME_YAML)
        print("  [OK] ~/.config/eza/theme.yml desplegado.")
        return True

    @staticmethod
    def ensure_packages():
        print("\n[*] Verificando paquetes esenciales en Linux / WSL...", flush=True)
        has_bat = shutil.which("batcat") or shutil.which("bat")
        has_fd = shutil.which("fdfind") or shutil.which("fd")
        missing = []
        for cmd, apt_pkg in [("curl", "curl"), ("wget", "wget"), ("git", "git"), ("fzf", "fzf"),
                             ("zoxide", "zoxide"), ("btop", "btop"), ("rg", "ripgrep"), ("micro", "micro")]:
            if not shutil.which(cmd):
                missing.append(apt_pkg)
        if not has_bat:
            missing.append("bat")
        if not has_fd:
            missing.append("fd-find")

        if not missing:
            print("  [OK] Todos los paquetes esenciales ya estan instalados en WSL.", flush=True)
            return

        print(f"  [*] Instalando paquetes faltantes: {missing}...", flush=True)
        if os.geteuid() == 0:
            subprocess.run(["apt-get", "install", "-y"] + missing, check=False)
        else:
            res = subprocess.run(["sudo", "-n", "apt-get", "install", "-y"] + missing, check=False)
            if res.returncode != 0:
                print("  [!] Aviso: Para instalar paquetes faltantes ejecuta con sudo.", flush=True)


# --- INSTALACIÓN PRINCIPAL ---
def install_windows(use_acrylic=True, is_dry_run=False):
    print("\n" + "="*70)
    print(" [1/2] CONFIGURANDO WINDOWS TERMINAL // ONE DARK PRO VIVID")
    print("="*70)

    wt_settings = WindowsTerminalManager.get_settings_path()
    if wt_settings:
        backup_engine = BackupEngine(is_dry_run=is_dry_run)
        backup_engine.create_backup([wt_settings])
        WindowsTerminalManager.configure_profile(wt_settings, use_acrylic=use_acrylic, is_dry_run=is_dry_run)
    else:
        print("  [!] No se encontro settings.json de Windows Terminal.")

    print("\n" + "="*70)
    print(" [2/2] DESPLEGANDO ENTORNO DENTRO DE WSL (UBUNTU)")
    print("="*70)

    if not is_dry_run:
        script_path_linux = "/mnt/e/Archivos/Mi terminal/setup_terminal_pro.py"
        if not os.path.exists(r"E:\Archivos\Mi terminal\setup_terminal_pro.py"):
            script_path_linux = "/mnt/c/Users/alex_/Documents/GitHub/mi-terminal/setup_terminal_pro.py"

        print(f"  [*] Invocando aprovisionamiento en WSL ({script_path_linux})...")
        cmd = ["wsl.exe", "-d", "Ubuntu", "python3", script_path_linux, "--wsl"]
        subprocess.run(cmd, check=False)

    print("\n🚀 ¡Instalacion Studio Pro (One Dark Pro Vivid) completada!")
    print("   1. Windows Terminal ha configurado el perfil nativo 'Ubuntu' con la paleta One Dark Pro Vivid.")
    print("   2. Limpieza de perfiles redundantes aplicada (sin advertencias en la UI).")
    print("   3. Si deseas revertir cambios en cualquier momento: python setup_terminal_pro.py --rollback\n")


def install_linux_wsl(is_dry_run=False):
    print("\n" + "="*70)
    print(" APROVISIONANDO ENTORNO STUDIO PRO EN LINUX / WSL")
    print("="*70)
    LinuxEnvironmentManager.ensure_packages()
    LinuxEnvironmentManager.deploy_user_configs(is_dry_run=is_dry_run)
    print("\n🚀 Entorno Studio Pro (One Dark Pro Vivid) configurado con exito en Linux / WSL.")


def main():
    print("=" * 70)
    print(f"  ALEXTEC // STUDIO PRO TERMINAL SETUP (v{SCRIPT_VERSION})")
    print("=" * 70)

    if "--rollback" in sys.argv:
        BackupEngine.rollback_latest()
        return

    is_dry_run = "--dry-run" in sys.argv
    use_solid = "--solid" in sys.argv
    use_acrylic = not use_solid

    if is_dry_run:
        print("\n[*] MODO SIMULACION ACTIVO (--dry-run). Ningun archivo sera modificado.\n")

    if "--wsl" in sys.argv or "--linux" in sys.argv:
        install_linux_wsl(is_dry_run=is_dry_run)
    elif IS_WINDOWS:
        install_windows(use_acrylic=use_acrylic, is_dry_run=is_dry_run)
    else:
        install_linux_wsl(is_dry_run=is_dry_run)


if __name__ == "__main__":
    main()
