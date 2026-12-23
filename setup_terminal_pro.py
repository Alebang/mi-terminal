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
     ALEXTEC // STUDIO PRO (CLAY SLATE) - TERMINAL PROVISIONER (V5.0)
================================================================================
 Instala la terminal tal y como esta configurada hoy (2026-11-13) en el sobremesa:

   INTERFAZ en paleta Clay Slate
     - Windows Terminal: esquema Clay Slate (black #30302e, legible), perfil
       "Ubuntu" opaco, adjustIndistinguishableColors=indexed, copiar/pegar con
       Ctrl+Shift+C / Ctrl+Shift+V.
     - Starship, eza, fastfetch, fzf, lazygit, tmux y btop en Clay Slate.

   CODIGO con los colores de Claude (claude-chat-dark) + ajustes del usuario
     - Variables en arena #e3d3b4, operadores en cian #5eeded, propiedades en
       rosa #f47b85 y puntuacion tenue #9aa0ad. Sin negritas ni cursivas.
     - bat (cat, man, vista previa de fzf), delta (git diff), micro, vim, glow,
       ble.sh, jq y la consola de Python 3.14.

   RENDIMIENTO Y COMPORTAMIENTO EN WSL
     - .wslconfig: red mirrored, dnsTunneling, autoProxy, vmIdleTimeout (10 min),
       autoMemoryReclaim=gradual. La memoria y el swap de cada equipo NO se tocan.
     - /etc/wsl.conf: appendWindowsPath=false (PATH sin /mnt/c, busquedas ~40x mas
       rapidas) + puente ~/.local/winbin con los .exe de Windows que se usan.
     - systemd: snapd, landscape y wsl-pro desactivados; Docker bajo demanda.
     - man sin restos "1m/0m" (groff 1.23), COLORTERM=truecolor, eza sin iconos
       en tuberias, xdg-open/BROWSER hacia Windows, portapapeles con UTF-8.

 Uso (desde Windows o desde WSL):
     python setup_terminal_pro.py              instalar / actualizar
     python setup_terminal_pro.py --dry-run    simular sin tocar nada
     python setup_terminal_pro.py --acrylic    perfil Ubuntu translucido
     python setup_terminal_pro.py --rollback   volver al ultimo snapshot
     python setup_terminal_pro.py --rollback-original   volver al estado previo
                                                        a la primera instalacion
 Cero dependencias externas de Python (solo libreria estandar).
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
    # line_buffering: los mensajes salen en orden aunque se mezclen con los de WSL
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

# --- CONSTANTES GLOBALES DE PLATAFORMA ---
IS_WINDOWS = sys.platform == "win32"
SCRIPT_VERSION = "5.0.0-PRO"

# --- PALETA CROMATICA DE LA TERMINAL: CLAY SLATE ---
# black = #30302e (con #1f1e1d, igual que el fondo, el texto "negro" era invisible)
THEME_PALETTE = {
    "name": "Clay Slate",
    "background": "#1f1e1d",
    "foreground": "#f0eee6",
    "black": "#30302e",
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

# ==============================================================================
#  ARCHIVOS DE CONFIGURACION (copia exacta de la configuracion actual)
# ==============================================================================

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

FASTFETCH_CONFIG_JSONC = """{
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
    "separator": " \\u276f "
  },
  "modules": [
    "title",
    {
      "type": "custom",
      "format": "\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500"
    },
    {
      "type": "os",
      "key": "OS",
      "keyColor": "38;2;106;155;203"
    },
    {
      "type": "kernel",
      "key": "Kernel",
      "keyColor": "38;2;188;209;202"
    },
    {
      "type": "uptime",
      "key": "Uptime",
      "keyColor": "38;2;139;163;112"
    },
    {
      "type": "cpu",
      "key": "CPU",
      "keyColor": "38;2;196;102;134"
    },
    {
      "type": "gpu",
      "key": "GPU",
      "keyColor": "38;2;196;102;134"
    },
    {
      "type": "memory",
      "key": "Memory",
      "keyColor": "38;2;212;162;127"
    },
    {
      "type": "disk",
      "folders": "/:/mnt/c:/mnt/e",
      "key": "Disk ({mountpoint})",
      "keyColor": "38;2;212;162;127"
    },
    {
      "type": "localip",
      "key": "IP",
      "keyColor": "38;2;188;209;202"
    },
    {
      "type": "custom",
      "format": "\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500\\u2500"
    },
    "colors"
  ]
}"""

BLERC_PRO_CONFIG = """_ble_contrib_fzf_base=/usr/share/doc/fzf/examples
ble-import -d integration/fzf-completion
ble-import -d integration/fzf-key-bindings
bleopt exec_errexit_mark=

# --- OPTIMIZACIONES DE RENDIMIENTO DE TECLADO (LATENCIA CERO // SOBREMESA CLAY SLATE) ---
bleopt highlight_syntax=1
bleopt highlight_timeout_sync=20
bleopt highlight_filename=
bleopt filename_ls_colors=
bleopt term_true_colors=semicolon
bleopt complete_auto_complete=0
bleopt complete_auto_history=0
bleopt history_share=0
bleopt history_lazyload=1

# Siempre resaltar opciones que empiezan por '-' en cualquier posición
function ble/progcolor/is-option-context { return 0; }

# Paleta de resaltado Clay Slate (codigo: colores exactos de Claude, claude-chat-dark)
ble-face -s syntax_command fg=#70b8ff
ble-face -s command_file fg=#70b8ff
ble-face -s command_alias fg=#70b8ff
ble-face -s command_function fg=#70b8ff
ble-face -s command_builtin fg=#70b8ff
ble-face -s command_directory fg=#70b8ff
ble-face -s argument_option fg=#f7ab5f
ble-face -s syntax_quoted fg=#9be963
ble-face -s syntax_quotation fg=#9be963
ble-face -s syntax_delimiter fg=#5eeded
ble-face -s syntax_varname fg=#fbad60
ble-face -s syntax_comment fg=#818898
ble-face -s auto_complete fg=#87867f
ble-face -s syntax_error none
ble-face -s filename_directory none
ble-face -s filename_other none

# Variables en paleta Clay Slate (sin esto ble.sh usa sus colores 256 por defecto: rosa, fucsia, violeta...)
ble-face -s syntax_param_expansion fg=#fbad60
ble-face -s varname_export fg=#d4a27f,bold
ble-face -s varname_number fg=#d4a27f
ble-face -s varname_readonly fg=#d98aa6
ble-face -s varname_empty fg=#87867f
ble-face -s varname_unset fg=#87867f
ble-face -s varname_new fg=#a3b87f
ble-face -s varname_array fg=#d97757,bold
ble-face -s varname_hash fg=#bcd1ca,bold
ble-face -s varname_expr fg=#c46686,bold
ble-face -s varname_transform fg=#bcd1ca,bold
# Resto de estilos en paleta Clay Slate (sustituyen los colores 256 por defecto de ble.sh)
# -- sintaxis
ble-face -s syntax_tilde fg=#9dbfe0,bold
ble-face -s syntax_glob fg=#d97757,bold
ble-face -s syntax_brace fg=#bcd1ca,bold
ble-face -s syntax_expr fg=#5eeded
ble-face -s syntax_function_name fg=#70b8ff
ble-face -s syntax_history_expansion fg=#ebdbbc,bg=#4a3b33
ble-face -s syntax_document fg=#9be963
ble-face -s syntax_document_begin fg=#9be963,bold
ble-face -s argument_error fg=#1f1e1d,bg=#de7367
# -- seleccion, busqueda (Ctrl+R) y menu de autocompletado
ble-face -s region fg=#f0eee6,bg=#4a3b33
ble-face -s region_match fg=#1f1e1d,bg=#d4a27f
ble-face -s region_target fg=#1f1e1d,bg=#9dbfe0
ble-face -s region_insert fg=#9dbfe0,bg=#30302e
ble-face -s menu_filter_input fg=#1f1e1d,bg=#ebdbbc
# -- estados y avisos
ble-face -s disabled fg=#87867f
ble-face -s overwrite_mode fg=#1f1e1d,bg=#bcd1ca
ble-face -s prompt_status_line fg=#f0eee6,bg=#30302e
ble-face -s command_suffix fg=#f0eee6,bg=#3a4a30
ble-face -s command_suffix_new fg=#f0eee6,bg=#5a3033
ble-face -s cmdinfo_cd_cdpath fg=#9dbfe0,bg=#30302e
ble-face -s vbell_erase bg=#30302e
# -- codigo: colores exactos de Claude (claude-chat-dark)
ble-face -s command_builtin_dot fg=#70b8ff
ble-face -s command_jobs fg=#70b8ff
ble-face -s command_keyword fg=#cc7bf4
ble-face -s syntax_escape fg=#5eeded
ble-face -s syntax_default fg=#e3d3b4
"""

VIMRC_PRO_CONFIG = """" ~/.vimrc - Clay Slate Configuration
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

VIM_ONEDARK_THEME = """" Vim color file - Clay Slate
" Converted & optimized for Vim 9+ with TrueColor (termguicolors)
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

" Codigo: criterio de colores de claude-chat-dark (app de Claude) con sus colores exactos (interfaz en Clay Slate)
let s:c_text     = "#e3d3b4"
let s:c_punct    = "#9aa0ad"
let s:c_operator = "#5eeded"
let s:c_comment= "#818898"
let s:c_keyword= "#cc7bf4"
let s:c_function= "#70b8ff"
let s:c_string = "#9be963"
let s:c_number = "#5eeded"
let s:c_type   = "#fbad60"
let s:c_tag    = "#f47b85"
let s:c_attr   = "#f0757f"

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

call s:HL('Normal',       s:c_text,         s:bg,         '')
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

" --- Codigo (sin negritas ni cursivas, como en Claude) ---
call s:HL('Comment'               , s:c_comment, '', 'none')
call s:HL('SpecialComment'        , s:c_comment, '', 'none')
call s:HL('Constant'              , s:c_number, '', 'none')
call s:HL('Number'                , s:c_number, '', 'none')
call s:HL('Float'                 , s:c_number, '', 'none')
call s:HL('Boolean'               , s:c_number, '', 'none')
call s:HL('Character'             , s:c_number, '', 'none')
call s:HL('String'                , s:c_string, '', 'none')
call s:HL('Identifier'            , s:c_type, '', 'none')
call s:HL('Function'              , s:c_function, '', 'none')
call s:HL('Statement'             , s:c_keyword, '', 'none')
call s:HL('Conditional'           , s:c_keyword, '', 'none')
call s:HL('Repeat'                , s:c_keyword, '', 'none')
call s:HL('Label'                 , s:c_keyword, '', 'none')
call s:HL('Keyword'               , s:c_keyword, '', 'none')
call s:HL('Exception'             , s:c_keyword, '', 'none')
call s:HL('Operator'              , s:c_operator, '', 'none')
call s:HL('PreProc'               , s:c_keyword, '', 'none')
call s:HL('Include'               , s:c_keyword, '', 'none')
call s:HL('Define'                , s:c_keyword, '', 'none')
call s:HL('Macro'                 , s:c_keyword, '', 'none')
call s:HL('PreCondit'             , s:c_keyword, '', 'none')
call s:HL('Type'                  , s:c_type, '', 'none')
call s:HL('StorageClass'          , s:c_keyword, '', 'none')
call s:HL('Structure'             , s:c_keyword, '', 'none')
call s:HL('Typedef'               , s:c_keyword, '', 'none')
call s:HL('Special'               , s:c_number, '', 'none')
call s:HL('SpecialChar'           , s:c_number, '', 'none')
call s:HL('Delimiter'             , s:c_punct, '', 'none')
call s:HL('Tag'                   , s:c_tag, '', 'none')
call s:HL('Debug'                 , s:c_keyword, '', 'none')
call s:HL('pythonStatement'       , s:c_keyword, '', 'none')
call s:HL('pythonFunction'        , s:c_function, '', 'none')
call s:HL('pythonClassName'       , s:c_type, '', 'none')
call s:HL('pythonConstant'        , s:c_number, '', 'none')
call s:HL('pythonBuiltin'         , s:c_function, '', 'none')
call s:HL('pythonBuiltinFunc'     , s:c_function, '', 'none')
call s:HL('pythonBuiltinType'     , s:c_type, '', 'none')
call s:HL('pythonClass'           , s:c_type, '', 'none')
call s:HL('pythonClassVar'        , s:c_keyword, '', 'none')
call s:HL('pythonDecorator'       , s:c_function, '', 'none')
call s:HL('pythonDecoratorName'   , s:c_function, '', 'none')
call s:HL('pythonImport'          , s:c_keyword, '', 'none')
call s:HL('pythonInclude'         , s:c_keyword, '', 'none')
call s:HL('pythonFrom'            , s:c_keyword, '', 'none')
call s:HL('pythonExceptions'      , s:c_type, '', 'none')
call s:HL('pythonOperator'        , s:c_keyword, '', 'none')
call s:HL('pythonExtraOperator'   , s:c_operator, '', 'none')
call s:HL('pythonBoolean'         , s:c_number, '', 'none')
call s:HL('pythonNone'            , s:c_number, '', 'none')
call s:HL('pythonDot'             , s:c_punct, '', 'none')
call s:HL('pythonEscape'          , s:c_number, '', 'none')
call s:HL('pythonBytesEscape'     , s:c_number, '', 'none')
call s:HL('pythonStrFormatting'   , s:c_number, '', 'none')
call s:HL('pythonDocstring'       , s:c_string, '', 'none')
call s:HL('htmlTag'               , s:c_punct, '', 'none')
call s:HL('htmlEndTag'            , s:c_punct, '', 'none')
call s:HL('htmlTagName'           , s:c_tag, '', 'none')
call s:HL('htmlSpecialTagName'    , s:c_tag, '', 'none')
call s:HL('htmlArg'               , s:c_attr, '', 'none')
call s:HL('xmlTag'                , s:c_punct, '', 'none')
call s:HL('xmlTagName'            , s:c_tag, '', 'none')
call s:HL('xmlEndTag'             , s:c_tag, '', 'none')
call s:HL('xmlAttrib'             , s:c_attr, '', 'none')
call s:HL('jsonKeyword'           , s:c_tag, '', 'none')
call s:HL('jsonString'            , s:c_string, '', 'none')
call s:HL('shVariable'            , s:c_type, '', 'none')
call s:HL('shDerefSimple'         , s:c_type, '', 'none')
call s:HL('shDeref'               , s:c_type, '', 'none')
call s:HL('shOption'              , s:c_type, '', 'none')
call s:HL('shStatement'           , s:c_function, '', 'none')
call s:HL('markdownH1'            , s:c_function, '', 'none')
call s:HL('markdownH2'            , s:c_function, '', 'none')
call s:HL('markdownH3'            , s:c_function, '', 'none')
call s:HL('markdownHeadingDelimiter', s:c_function, '', 'none')
call s:HL('markdownCode'          , s:c_string, '', 'none')
call s:HL('Underlined',   s:c_number,  '', 'underline')
call s:HL('Todo',         '#ebdbbc',   s:bg, 'bold')
call s:HL('Error',        s:red,       s:bg, 'bold')
call s:HL('markdownBold', s:c_text,    '', 'bold')
call s:HL('markdownItalic', s:c_text,  '', 'italic')
"""

VIM_PYTHON_AFTER = """" True/False/None como constantes (no como funciones integradas) y nombres de clase como tipos,
" igual que el criterio de colores de Claude. Colores en ~/.vim/colors/onedark.vim
syn keyword pythonConstant True False None
syn match pythonClassName "\\%(\\<class\\s\\+\\)\\@<=\\h\\w*" contained
syn keyword pythonStatement class nextgroup=pythonClassName skipwhite
syn keyword pythonBuiltinType str int float bool list dict set tuple bytes bytearray object type complex frozenset range
"""

MICRO_SETTINGS_JSON = """{
    "colorscheme": "clay-slate",
    "softwrap": true,
    "tabsize": 4,
    "autoindent": true,
    "mouse": true,
    "scrollbar": true
}
"""

MICRO_CLAY_SLATE_THEME = """# Clay Slate para micro: paleta de Windows Terminal / starship / eza.
# Codigo: colores exactos de claude-chat-dark (app de Claude). Interfaz: Clay Slate.
color-link default "#e3d3b4,#1f1e1d"
color-link comment "#818898"
color-link identifier "#70b8ff"
color-link identifier.class "#fbad60"
color-link identifier.var "#fbad60"
color-link constant "#5eeded"
color-link constant.number "#5eeded"
color-link constant.bool "#5eeded"
color-link constant.specialChar "#5eeded"
color-link constant.string "#9be963"
color-link constant.string.char "#5eeded"
color-link statement "#cc7bf4"
color-link symbol "#9aa0ad"
color-link symbol.operator "#5eeded"
color-link symbol.brackets "#9aa0ad"
color-link symbol.tag "#f47b85"
color-link preproc "#cc7bf4"
color-link type "#fbad60"
color-link type.keyword "#cc7bf4"
color-link special "#5eeded"
color-link underlined "underline #5eeded"
color-link error "bold #c9585f"
color-link todo "bold #ebdbbc"
color-link hlsearch "#1f1e1d,#d4a27f"
color-link statusline "#f0eee6,#30302e"
color-link tabbar "#87867f,#1f1e1d"
color-link indent-char "#30302e"
color-link line-number "#87867f,#1f1e1d"
color-link current-line-number "bold #d97757,#1f1e1d"
color-link cursor-line "#262624"
color-link color-column "#262624"
color-link gutter-error "#c9585f"
color-link gutter-warning "#d4a27f"
color-link diff-added "#9be963"
color-link diff-modified "#f7ab5f"
color-link diff-deleted "#f47b85"
color-link selection "#f0eee6,#4a3b33"
color-link match-brace "#1f1e1d,#d97757"
color-link scrollbar "#87867f"
color-link divider "#30302e"
color-link message "#f0eee6"
color-link error-message "bold #c9585f"
"""

LAZYGIT_CONFIG_YML = """# Tema Clay Slate (misma paleta que Windows Terminal / starship / eza)
gui:
  theme:
    activeBorderColor:
      - '#d97757'
      - bold
    inactiveBorderColor:
      - '#87867f'
    searchingActiveBorderColor:
      - '#d4a27f'
      - bold
    selectedLineBgColor:
      - '#30302e'
    optionsTextColor:
      - '#6a9bcb'
    defaultFgColor:
      - '#f0eee6'
    unstagedChangesColor:
      - '#c9585f'
    cherryPickedCommitBgColor:
      - '#c46686'
    cherryPickedCommitFgColor:
      - '#1f1e1d'
"""

# "@HOME@" se sustituye por la carpeta personal al instalar (glow necesita la ruta absoluta)
GLOW_CONFIG_YML = """# style name or JSON path (default "auto")
style: "@HOME@/.config/glow/clay-slate.json"
# mouse support (TUI-mode only)
mouse: false
# use pager to display markdown
pager: false
# word-wrap at width
width: 80
# show all files, including hidden and ignored.
all: false
"""

GLOW_CLAY_SLATE_JSON = """{
  "document": {
    "block_prefix": "\\n",
    "block_suffix": "\\n",
    "color": "#f0eee6",
    "margin": 2
  },
  "block_quote": {
    "indent": 1,
    "indent_token": "│ ",
    "color": "#87867f",
    "italic": true
  },
  "paragraph": {},
  "list": {
    "level_indent": 2
  },
  "heading": {
    "block_suffix": "\\n",
    "color": "#d97757",
    "bold": true
  },
  "h1": {
    "prefix": " ",
    "suffix": " ",
    "color": "#1f1e1d",
    "background_color": "#d97757",
    "bold": true
  },
  "h2": {
    "prefix": "## ",
    "color": "#d97757"
  },
  "h3": {
    "prefix": "### ",
    "color": "#d4a27f"
  },
  "h4": {
    "prefix": "#### ",
    "color": "#ebdbbc"
  },
  "h5": {
    "prefix": "##### ",
    "color": "#bcd1ca"
  },
  "h6": {
    "prefix": "###### ",
    "color": "#87867f",
    "bold": false
  },
  "text": {},
  "strikethrough": {
    "crossed_out": true,
    "color": "#87867f"
  },
  "emph": {
    "italic": true,
    "color": "#ebdbbc"
  },
  "strong": {
    "bold": true,
    "color": "#faf9f5"
  },
  "hr": {
    "color": "#87867f",
    "format": "\\n────────────────────────────────────────\\n"
  },
  "item": {
    "block_prefix": "• "
  },
  "enumeration": {
    "block_prefix": ". "
  },
  "task": {
    "ticked": "[✓] ",
    "unticked": "[ ] "
  },
  "link": {
    "color": "#6a9bcb",
    "underline": true
  },
  "link_text": {
    "color": "#9dbfe0",
    "bold": true
  },
  "image": {
    "color": "#6a9bcb",
    "underline": true
  },
  "image_text": {
    "color": "#87867f",
    "format": "Imagen: {{.text}} →"
  },
  "code": {
    "prefix": " ",
    "suffix": " ",
    "color": "#d97757",
    "background_color": "#30302e"
  },
  "code_block": {
    "color": "#e3d3b4",
    "margin": 2,
    "chroma": {
      "text": {
        "color": "#e3d3b4"
      },
      "error": {
        "color": "#1f1e1d",
        "background_color": "#de7367"
      },
      "comment": {
        "color": "#818898"
      },
      "comment_preproc": {
        "color": "#cc7bf4"
      },
      "keyword": {
        "color": "#cc7bf4"
      },
      "keyword_reserved": {
        "color": "#cc7bf4"
      },
      "keyword_namespace": {
        "color": "#cc7bf4"
      },
      "keyword_type": {
        "color": "#fbad60"
      },
      "operator": {
        "color": "#5eeded"
      },
      "punctuation": {
        "color": "#9aa0ad"
      },
      "name": {
        "color": "#e3d3b4"
      },
      "name_builtin": {
        "color": "#70b8ff"
      },
      "name_tag": {
        "color": "#f47b85"
      },
      "name_attribute": {
        "color": "#f0757f"
      },
      "name_class": {
        "color": "#fbad60"
      },
      "name_constant": {
        "color": "#5eeded"
      },
      "name_decorator": {
        "color": "#70b8ff"
      },
      "name_exception": {
        "color": "#fbad60"
      },
      "name_function": {
        "color": "#70b8ff"
      },
      "name_other": {
        "color": "#e3d3b4"
      },
      "literal": {
        "color": "#5eeded"
      },
      "literal_number": {
        "color": "#5eeded"
      },
      "literal_date": {
        "color": "#5eeded"
      },
      "literal_string": {
        "color": "#9be963"
      },
      "literal_string_escape": {
        "color": "#5eeded"
      },
      "generic_deleted": {
        "color": "#f47b85"
      },
      "generic_emph": {
        "italic": true
      },
      "generic_inserted": {
        "color": "#9be963"
      },
      "generic_strong": {
        "bold": true
      },
      "generic_subheading": {
        "color": "#818898"
      },
      "background": {
        "background_color": "#262624"
      }
    }
  },
  "table": {},
  "definition_list": {},
  "definition_term": {},
  "definition_description": {
    "block_prefix": "\\n→ "
  },
  "html_block": {},
  "html_span": {}
}"""

BAT_CLAUDE_CODE_THEME = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>name</key><string>Claude Code</string>
<key>comment</key><string>Colores exactos de claude-chat-dark (app de Claude) sobre el fondo Clay Slate</string>
<key>settings</key><array>
<dict><key>settings</key><dict><key>background</key><string>#1f1e1d</string><key>foreground</key><string>#eaecf0</string><key>caret</key><string>#d97757</string><key>lineHighlight</key><string>#262624</string><key>selection</key><string>#4a3b33</string><key>gutterForeground</key><string>#87867f</string></dict></dict>
<dict><key>name</key><string>Codigo (variables y texto normal)</string><key>scope</key><string>source</string><key>settings</key><dict><key>foreground</key><string>#e3d3b4</string></dict></dict>
<dict><key>name</key><string>Comentarios</string><key>scope</key><string>comment, punctuation.definition.comment</string><key>settings</key><dict><key>foreground</key><string>#818898</string></dict></dict>
<dict><key>name</key><string>Puntuacion</string><key>scope</key><string>punctuation, meta.brace, entity.name.namespace</string><key>settings</key><dict><key>foreground</key><string>#9aa0ad</string></dict></dict>
<dict><key>name</key><string>Palabras clave</string><key>scope</key><string>keyword, storage, variable.language</string><key>settings</key><dict><key>foreground</key><string>#cc7bf4</string></dict></dict>
<dict><key>name</key><string>Operadores</string><key>scope</key><string>keyword.operator, keyword.operator.assignment</string><key>settings</key><dict><key>foreground</key><string>#5eeded</string></dict></dict>
<dict><key>name</key><string>Accesos con punto</string><key>scope</key><string>keyword.operator.accessor, punctuation.accessor</string><key>settings</key><dict><key>foreground</key><string>#9aa0ad</string></dict></dict>
<dict><key>name</key><string>Paginas de man (documentacion, no codigo)</string><key>scope</key><string>source.man</string><key>settings</key><dict><key>foreground</key><string>#eaecf0</string></dict></dict>
<dict><key>name</key><string>Operadores con nombre</string><key>scope</key><string>keyword.operator.expression, keyword.operator.new, keyword.operator.word, keyword.operator.logical.python, keyword.operator.instanceof, keyword.operator.sizeof, keyword.operator.textual, keyword.operator.as, keyword.operator.in, keyword.operator.wordlike, keyword.operator.type, meta.diff.range, punctuation.definition.range.diff, punctuation.definition.list.begin.markdown</string><key>settings</key><dict><key>foreground</key><string>#cc7bf4</string></dict></dict>
<dict><key>name</key><string>Textos</string><key>scope</key><string>string, punctuation.definition.string</string><key>settings</key><dict><key>foreground</key><string>#9be963</string></dict></dict>
<dict><key>name</key><string>Regex</string><key>scope</key><string>string.regexp</string><key>settings</key><dict><key>foreground</key><string>#96e35f</string></dict></dict>
<dict><key>name</key><string>Numeros y constantes</string><key>scope</key><string>constant.numeric, constant.language, constant.character, constant.other.symbol, keyword.other.unit, support.constant, constant.other.color, constant.other.enum, entity.name.variable.enum-member, constant.other.timestamp, constant.other.date, markup.underline.link</string><key>settings</key><dict><key>foreground</key><string>#5eeded</string></dict></dict>
<dict><key>name</key><string>Etiquetas y claves</string><key>scope</key><string>entity.name.tag, support.type.property-name, meta.object-literal.key, source.json meta.mapping.key string, source.json meta.mapping.key punctuation.definition.string, meta.mapping.key string.unquoted, constant.other.object.key, constant.other.object.key string, variable.other.key.toml, markup.deleted, punctuation.definition.deleted.diff</string><key>settings</key><dict><key>foreground</key><string>#f47b85</string></dict></dict>
<dict><key>name</key><string>Atributos</string><key>scope</key><string>entity.other.attribute-name</string><key>settings</key><dict><key>foreground</key><string>#f0757f</string></dict></dict>
<dict><key>name</key><string>Importante</string><key>scope</key><string>keyword.other.important</string><key>settings</key><dict><key>foreground</key><string>#f47b85</string><key>fontStyle</key><string>bold</string></dict></dict>
<dict><key>name</key><string>JSON invalido</string><key>scope</key><string>source.json invalid.illegal</string><key>settings</key><dict><key>foreground</key><string>#f47b85</string><key>fontStyle</key><string>underline</string></dict></dict>
<dict><key>name</key><string>Funciones</string><key>scope</key><string>entity.name.function, support.function, variable.function, meta.function-call.generic.python, meta.diff, punctuation.definition.from-file.diff, punctuation.definition.to-file.diff</string><key>settings</key><dict><key>foreground</key><string>#70b8ff</string></dict></dict>
<dict><key>name</key><string>Parametros</string><key>scope</key><string>variable.parameter, markup.changed, punctuation.definition.changed.diff</string><key>settings</key><dict><key>foreground</key><string>#f7ab5f</string></dict></dict>
<dict><key>name</key><string>Variables</string><key>scope</key><string>variable.other.normal, punctuation.definition.variable, source.shell variable.other, variable.css, variable.argument.css, variable.scss</string><key>settings</key><dict><key>foreground</key><string>#fbad60</string></dict></dict>
<dict><key>name</key><string>Tipos y clases</string><key>scope</key><string>entity.name.type, entity.name.class, entity.other.inherited-class, support.class, support.type, variable.other.alias.yaml</string><key>settings</key><dict><key>foreground</key><string>#fbad60</string></dict></dict>
<dict><key>name</key><string>Insertado</string><key>scope</key><string>markup.inserted, punctuation.definition.inserted.diff, markup.inline.raw, markup.raw.inline, markup.raw.inline punctuation, constant.other.reference.link.markdown</string><key>settings</key><dict><key>foreground</key><string>#9be963</string></dict></dict>
<dict><key>name</key><string>Titulos</string><key>scope</key><string>markup.heading, entity.name.section, punctuation.definition.heading, meta.separator.markdown</string><key>settings</key><dict><key>foreground</key><string>#70b8ff</string><key>fontStyle</key><string>bold</string></dict></dict>
<dict><key>name</key><string>Negrita</string><key>scope</key><string>markup.bold</string><key>settings</key><dict><key>fontStyle</key><string>bold</string></dict></dict>
<dict><key>name</key><string>Cursiva</string><key>scope</key><string>markup.italic</string><key>settings</key><dict><key>fontStyle</key><string>italic</string></dict></dict>
<dict><key>name</key><string>Interpolaciones</string><key>scope</key><string>meta.template.expression, meta.embedded.line, meta.embedded.interpolation</string><key>settings</key><dict><key>foreground</key><string>#e3d3b4</string></dict></dict>
<dict><key>name</key><string>Propiedades</string><key>scope</key><string>variable.other.property, variable.other.object.property, variable.other.member, support.variable.property, meta.property-name</string><key>settings</key><dict><key>foreground</key><string>#f47b85</string></dict></dict>
</array></dict></plist>
"""

PYTHON_STARTUP_PY = """# ~/.config/python/startup.py  (lo carga la consola interactiva via PYTHONSTARTUP)
# Colores del codigo en la consola de Python 3.14+: colores exactos de
# claude-chat-dark (app de Claude). Solo afecta al resaltado de codigo.
def _clay_slate_code():
    try:
        import _colorize as c
        from dataclasses import replace
    except Exception:
        return
    rgb = lambda h: "\\x1b[38;2;%d;%d;%dm" % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    try:
        syntax = replace(
            c.default_theme.syntax,
            keyword=rgb("#cc7bf4"),
            soft_keyword=rgb("#cc7bf4"),
            keyword_constant=rgb("#5eeded"),
            number=rgb("#5eeded"),
            builtin=rgb("#70b8ff"),
            definition=rgb("#70b8ff"),
            string=rgb("#9be963"),
            comment=rgb("#818898"),
            op=rgb("#5eeded"),
        )
        c.set_theme(replace(c.default_theme, syntax=syntax))
    except Exception:
        pass

_clay_slate_code()
del _clay_slate_code
"""

TMUX_CONF = """# ==========================================
# ALEXTEC // NET_OS - TMUX CLAY SLATE CONFIG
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

# --- ESTETICA CLAY SLATE ---
set -g status-position bottom
set -g status-justify left
set -g status-style "bg=#1f1e1d,fg=#e8e6dc"

# Bordes de paneles
set -g pane-border-style "fg=#30302e"
set -g pane-active-border-style "fg=#d4a27f"

# Lado izquierdo de la barra de estado
set -g status-left-length 50
set -g status-left "#[fg=#1f1e1d,bg=#d97757,bold] 󰕈 ALEXTEC #[fg=#d97757,bg=#30302e,nobold]#[fg=#d4a27f,bg=#30302e,bold] #S #[fg=#30302e,bg=#1f1e1d,nobold] "

# Ventanas (pestanas)
setw -g window-status-separator " "
setw -g window-status-format "#[fg=#87867f,bg=#30302e] #I  #W #[fg=#30302e,bg=#1f1e1d]"
setw -g window-status-current-format "#[fg=#1f1e1d,bg=#d4a27f,bold] #I  #W #[fg=#d4a27f,bg=#1f1e1d,nobold]"

# Lado derecho de la barra de estado
set -g status-right-length 80
set -g status-right "#[fg=#30302e,bg=#1f1e1d]#[fg=#f0eee6,bg=#30302e,bold] ⚡ ICE:SECURE #[fg=#9dbfe0,bg=#30302e]#[fg=#1f1e1d,bg=#9dbfe0,bold] 🕒 %H:%M #[fg=#9dbfe0,bg=#1f1e1d]"

# Mensajes, modo copia, reloj y numeros de panel en Clay Slate (por defecto son amarillo/azul de tmux)
set -g message-style "bg=#30302e,fg=#f0eee6"
set -g message-command-style "bg=#30302e,fg=#d4a27f"
setw -g mode-style "bg=#4a3b33,fg=#f0eee6"
setw -g clock-mode-colour "#d97757"
set -g display-panes-active-colour "#d97757"
set -g display-panes-colour "#87867f"
"""

BTOP_CLAY_SLATE_THEME = """# Clay Slate para btop: misma paleta que Windows Terminal / starship / eza / fastfetch
theme[main_bg]=""
theme[main_fg]="#f0eee6"
theme[title]="#ebdbbc"
theme[hi_fg]="#d97757"
theme[selected_bg]="#30302e"
theme[selected_fg]="#f0eee6"
theme[inactive_fg]="#87867f"
theme[graph_text]="#d4a27f"
theme[meter_bg]="#30302e"
theme[proc_misc]="#9dbfe0"
theme[cpu_box]="#d97757"
theme[mem_box]="#d4a27f"
theme[net_box]="#6a9bcb"
theme[proc_box]="#8ba370"
theme[div_line]="#30302e"
theme[temp_start]="#8ba370"
theme[temp_mid]="#d4a27f"
theme[temp_end]="#c9585f"
theme[cpu_start]="#8ba370"
theme[cpu_mid]="#d4a27f"
theme[cpu_end]="#c9585f"
theme[free_start]="#8ba370"
theme[free_mid]="#a3b87f"
theme[free_end]="#bcd1ca"
theme[cached_start]="#6a9bcb"
theme[cached_mid]="#9dbfe0"
theme[cached_end]="#bcd1ca"
theme[available_start]="#d4a27f"
theme[available_mid]="#ebdbbc"
theme[available_end]="#f0eee6"
theme[used_start]="#d4a27f"
theme[used_mid]="#d97757"
theme[used_end]="#c9585f"
theme[download_start]="#6a9bcb"
theme[download_mid]="#9dbfe0"
theme[download_end]="#bcd1ca"
theme[upload_start]="#c46686"
theme[upload_mid]="#d98aa6"
theme[upload_end]="#d97757"
theme[process_start]="#8ba370"
theme[process_mid]="#d4a27f"
theme[process_end]="#d97757"
"""

XDG_OPEN_WSL = """#!/bin/sh
# xdg-open para WSL: abre URLs y archivos/carpetas con el programa predeterminado de Windows.
# (Sustituye a wslu, que no esta en los repositorios de Ubuntu 26.04)
[ $# -ge 1 ] || { echo "uso: xdg-open <archivo|carpeta|URL>" >&2; exit 1; }
case "$1" in
  *://*|mailto:*) target="$1" ;;
  *) [ -e "$1" ] || { echo "xdg-open: no existe: $1" >&2; exit 2; }
     target=$(wslpath -w "$(realpath "$1")") ;;
esac
/mnt/c/WINDOWS/explorer.exe "$target" >/dev/null 2>&1
exit 0
"""

# Primera linea util del .bashrc (antes de la guarda interactiva): winbin al final del PATH
BASHRC_PATH_LINE = """# Herramientas de Windows enlazadas (appendWindowsPath=false en /etc/wsl.conf).
# Al final del PATH y en ext4: busquedas rapidas, sin recorrer /mnt/c.
case ":$PATH:" in *":$HOME/.local/winbin:"*) ;; *) PATH="$PATH:$HOME/.local/winbin" ;; esac
"""

# Bloque ALEXTEC del .bashrc (de la cabecera "STUDIO SLATE PRO" al marcador final)
BASHRC_PRO_CONTENT = """# ==============================================================================
#            ALEXTEC // STUDIO SLATE PRO SHELL ENVIRONMENT (V4.0)
# ==============================================================================

# 0. COLOR VERDADERO: Windows Terminal lo soporta pero no define COLORTERM.
#    Sin esto delta/lazygit/glow aproximan la paleta Clay Slate a 256 colores.
[ -n "$WT_SESSION" ] && export COLORTERM=truecolor

# 1. PRE-ENGANCHE BLE.SH (la guardia de sesion interactiva esta al principio del archivo)
[ -f "$HOME/.local/share/blesh/ble.sh" ] && source "$HOME/.local/share/blesh/ble.sh" --noattach

# 2. ESPACIO DE TRABAJO DUAL (WINDOWS /mnt + LINUX NATIVO ext4)
export DEV_WORKSPACE="$HOME/dev"
[ -d "$DEV_WORKSPACE" ] || mkdir -p "$DEV_WORKSPACE"
alias cdev='cd "$DEV_WORKSPACE"'

# Atajos bimodales rapidos hacia Windows
_winhome() {
    local _u
    # Camino rapido: mismo usuario en Linux y Windows (evita lanzar cmd.exe, ~160 ms)
    if [ -d "/mnt/c/Users/$USER" ]; then echo "/mnt/c/Users/$USER"; return; fi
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
    # Color verdadero en micro dentro de Windows Terminal (paleta Clay Slate exacta)
    [ -n "$WT_SESSION" ] && export MICRO_TRUECOLOR=1
    alias nano='micro'
fi

# 4. ALIAS MODERNOS EN RUST/GO CON PRESERVACION DE TUBERIAS
if command -v eza >/dev/null 2>&1; then
    alias ls='eza --icons=auto --group-directories-first'
    alias ll='eza -la --icons=auto --git --group-directories-first'
    alias la='eza -a --icons=auto --group-directories-first'
    alias lt='eza --tree --level=2 --icons=auto'
    alias tree='eza --tree --icons=auto'
fi

if command -v batcat >/dev/null 2>&1; then
    alias cat='batcat --paging=never'
    export BAT_THEME="claude-code"
    export MANPAGER="sh -c 'col -bx | batcat -l man -p'"
elif command -v bat >/dev/null 2>&1; then
    alias cat='bat --paging=never'
    export BAT_THEME="claude-code"
    export MANPAGER="sh -c 'col -bx | bat -l man -p'"
fi
# groff 1.23 (Ubuntu 26.04) manda negritas como codigos ESC[1m que "col -bx" destroza
# (salian restos tipo "1mNAME0m"). Con -c usa el formato clasico, que col limpia bien.
[ -n "$MANPAGER" ] && export MANROFFOPT="-c"

# Colores de codigo: los exactos de Claude (claude-chat-dark).
# jq: null:false:true:numeros:textos:arrays:objetos:claves
export JQ_COLORS="38;2;94;237;237:38;2;94;237;237:38;2;94;237;237:38;2;94;237;237:38;2;155;233;99:38;2;154;160;173:38;2;154;160;173:38;2;244;123;133"
# Consola interactiva de Python 3.14+ (resaltado de codigo)
export PYTHONSTARTUP="$HOME/.config/python/startup.py"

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
alias lzd='lazydocker'

# 6. UTILIDADES DE RENDIMIENTO Y RESILIENCIA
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
# pbpaste       : pega el portapapeles en la salida
#                 (no se llama "paste" para no tapar /usr/bin/paste, que une archivos por columnas)
# Restos de la version anterior (alias pbpaste='paste' y funcion paste) en sesiones ya abiertas
unalias pbpaste 2>/dev/null; unset -f paste 2>/dev/null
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
    pbpaste() { powershell.exe -NoProfile -Command "Get-Clipboard -Raw" 2>/dev/null | tr -d '\\r'; }
elif command -v wl-copy >/dev/null 2>&1; then
    copy() { if [ $# -gt 0 ]; then cat -- "$@" | wl-copy; else wl-copy; fi; }
    pbpaste() { wl-paste; }
elif command -v xclip >/dev/null 2>&1; then
    copy() { if [ $# -gt 0 ]; then cat -- "$@" | xclip -selection clipboard; else xclip -selection clipboard; fi; }
    pbpaste() { xclip -selection clipboard -o; }
fi
if declare -F copy >/dev/null 2>&1; then
    alias pbcopy='copy'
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

# Navegador: URLs y archivos se abren con el programa predeterminado de Windows
export BROWSER="$HOME/.local/winbin/xdg-open"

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

BASHRC_END_MARKER = "# --- END STUDIO PRO CONFIG ---"

# delta (git diff): tema de codigo de bat "claude-code" y fondos de diff Clay Slate
GIT_DELTA_CONFIG = [
    ("core.pager", "delta"),
    ("interactive.difffilter", "delta --color-only"),
    ("delta.navigate", "true"),
    ("delta.side-by-side", "true"),
    ("delta.line-numbers", "true"),
    ("delta.syntax-theme", "claude-code"),
    ("delta.plus-style", "syntax #273024"),
    ("delta.minus-style", "syntax #3a2526"),
    ("delta.plus-emph-style", "syntax bold #3a4a30"),
    ("delta.minus-emph-style", "syntax bold #5a3033"),
    ("delta.line-numbers-zero-style", "#87867f"),
    ("delta.line-numbers-plus-style", "#8ba370"),
    ("delta.line-numbers-minus-style", "#c9585f"),
    ("delta.file-style", "bold #d97757"),
    ("delta.hunk-header-style", "file line-number syntax"),
    ("delta.hunk-header-decoration-style", "#87867f box"),
    ("merge.conflictstyle", "diff3"),
    ("diff.colormoved", "default"),
]

# .wslconfig: claves que se fijan. memory y swap NO se tocan (dependen de cada equipo).
WSLCONFIG_SETTINGS = {
    "wsl2": {
        "networkingMode": "mirrored",
        "dnsTunneling": "true",
        "autoProxy": "true",
        "vmIdleTimeout": "600000",
    },
    "experimental": {
        "sparseVhd": "true",
        "autoMemoryReclaim": "gradual",
    },
}
# Claves que en WSL 2.x van en [wsl2] y no en [experimental]
WSLCONFIG_MOVE_TO_WSL2 = ("dnsTunneling", "autoProxy", "networkingMode", "firewall", "dnsProxy")

# Ejecutables de Windows enlazados en ~/.local/winbin ({user} = usuario de Windows)
WINBIN_TARGETS = [
    "/mnt/c/WINDOWS/system32/cmd.exe",
    "/mnt/c/WINDOWS/system32/clip.exe",
    "/mnt/c/WINDOWS/explorer.exe",
    "/mnt/c/WINDOWS/system32/notepad.exe",
    "/mnt/c/WINDOWS/system32/wsl.exe",
    "/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/powershell.exe",
    "/mnt/c/Program Files/PowerShell/7/pwsh.exe",
    "/mnt/c/Users/{user}/AppData/Local/Programs/Microsoft VS Code/bin/code",
]

# Servicios de systemd: desactivados (no se usan en WSL) y Docker bajo demanda
SYSTEMD_DISABLE = ["snapd.service", "snapd.socket", "snapd.seeded.service",
                   "landscape-client.service", "wsl-pro.service"]
SYSTEMD_DOCKER_ON_DEMAND = (["docker.service", "containerd.service"], "docker.socket")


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
            else:
                manifest.append({"src": str(src_path), "backup": None})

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
                src.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(bkp, src)
                print(f"  [RESTORE] {src.name} restaurado con exito.")
        print("\n🚀 Rollback completado con exito. Tu entorno anterior ha sido restaurado.")
        return True


# --- CLASE DE GESTION DE WINDOWS TERMINAL ---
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
    def _set_copy_paste_keys(data):
        """Copiar/pegar con Ctrl+Shift+C / Ctrl+Shift+V (Ctrl+C vuelve a interrumpir procesos)."""
        actions = data.setdefault("actions", [])
        keys = data.setdefault("keybindings", [])
        wanted = {"copy": "ctrl+shift+c", "paste": "ctrl+shift+v"}
        for kind, combo in wanted.items():
            ids = []
            for a in actions:
                cmd = a.get("command")
                action = cmd.get("action") if isinstance(cmd, dict) else cmd
                if action == kind and a.get("id"):
                    ids.append(a["id"])
            if not ids:
                new_id = f"User.{kind}.ClaySlate"
                command = {"action": "copy", "singleLine": False} if kind == "copy" else "paste"
                actions.append({"command": command, "id": new_id})
                ids = [new_id]
            found = False
            for k in keys:
                if k.get("id") in ids:
                    k["keys"] = combo
                    found = True
            if not found:
                keys.append({"id": ids[0], "keys": combo})

    @staticmethod
    def configure_profile(settings_path, use_acrylic=False, is_dry_run=False, distro="Ubuntu"):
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

        # 1. Esquema Clay Slate (se sustituye si ya existia)
        schemes = data.setdefault("schemes", [])
        schemes = [s for s in schemes if s.get("name") not in (THEME_PALETTE["name"], "One Dark Pro Vivid")]
        schemes.append(dict(THEME_PALETTE))
        data["schemes"] = schemes
        data["initialCols"] = 126
        data["initialRows"] = 30

        # 2. Perfil nativo Ubuntu
        profiles = data.setdefault("profiles", {})
        plist = profiles.setdefault("list", []) if isinstance(profiles, dict) else profiles
        ubuntu_profile = next((p for p in plist if str(p.get("name", "")).lower().startswith("ubuntu")), None)
        if not ubuntu_profile:
            ubuntu_profile = {"name": "Ubuntu", "commandline": f"wsl.exe -d {distro}", "hidden": False}
            plist.append(ubuntu_profile)
            print("  [OK] Perfil 'Ubuntu' creado.")
        ubuntu_profile.update({
            "colorScheme": THEME_PALETTE["name"],
            "useAcrylic": use_acrylic,
            "opacity": 92 if use_acrylic else 100,
            # 'always' altera tambien los colores RGB exactos (Starship, eza, ble.sh, codigo)
            "adjustIndistinguishableColors": "indexed",
            "startingDirectory": f"//wsl.localhost/{distro}/mnt",
            "cursorColor": "#d97757",
            "cursorShape": "filledBox",
            "tabTitle": "STATION // PRO_OS",
            "suppressApplicationTitle": True,
            "backgroundImage": None,
            "font": {"face": "JetBrainsMono NF", "size": 11.0, "features": {"calt": 1}},
        })
        for k in ["backgroundImageAlignment", "backgroundImageOpacity", "backgroundImageStretchMode", "icon"]:
            ubuntu_profile.pop(k, None)
        print("  [OK] Perfil 'Ubuntu': Clay Slate, " + ("translucido" if use_acrylic else "opaco") +
              ", adjustIndistinguishableColors=indexed.")

        # Limpiar cualquier perfil paralelo residual 'Ubuntu Pro // Studio'
        plist[:] = [p for p in plist if p.get("name") != "Ubuntu Pro // Studio" and p.get("guid") != "{5a20d41e-355b-478a-a71a-283995874492}"]

        # 3. Copiar / pegar
        WindowsTerminalManager._set_copy_paste_keys(data)
        print("  [OK] Copiar/pegar: Ctrl+Shift+C / Ctrl+Shift+V.")

        # 4. Perfil nativo como predeterminado
        target_guid = ubuntu_profile.get("guid")
        if target_guid:
            data["defaultProfile"] = target_guid
            print(f"  [OK] 'Ubuntu' ({target_guid}) establecido como perfil predeterminado.")

        if is_dry_run:
            print("  [DRY-RUN] Modificaciones en Windows Terminal simuladas con exito.")
            return True

        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("  [OK] Archivo settings.json guardado correctamente.")
        return True


# --- EDICION DE ARCHIVOS INI CONSERVANDO COMENTARIOS (.wslconfig, /etc/wsl.conf) ---
_INI_SECTION = re.compile(r"^\s*\[(.+?)\]\s*$")


def _ini_find(lines, section, key):
    """(indice de la cabecera de la seccion o None, indice de la clave o None, fin de la seccion)."""
    head, found, end, cur = None, None, len(lines), None
    for i, line in enumerate(lines):
        m = _INI_SECTION.match(line)
        if m:
            if cur == section:
                end = i
                break
            cur = m.group(1).strip()
            if cur == section:
                head = i
            continue
        if cur == section and re.match(rf"^\s*{re.escape(key)}\s*=", line, re.I):
            found = i
    return head, found, end


def ini_get(text, section, key):
    lines = text.splitlines()
    _, found, _ = _ini_find(lines, section, key)
    return lines[found].split("=", 1)[1].strip() if found is not None else None


def ini_set(text, section, key, value, sep="="):
    lines = text.splitlines()
    head, found, end = _ini_find(lines, section, key)
    new = f"{key}{sep}{value}"
    if found is not None:
        lines[found] = new
    elif head is not None:
        pos = end
        while pos > head + 1 and not lines[pos - 1].strip():
            pos -= 1
        lines.insert(pos, new)
    else:
        if lines and lines[-1].strip():
            lines.append("")
        lines += [f"[{section}]", new]
    return "\n".join(lines) + "\n"


def ini_remove(text, section, key):
    lines = text.splitlines()
    _, found, _ = _ini_find(lines, section, key)
    if found is not None:
        del lines[found]
    return "\n".join(lines) + "\n"


# --- .wslconfig (lado Windows) ---
def configure_wslconfig(path, is_dry_run=False):
    """Fija red mirrored, DNS por tunel, vmIdleTimeout y autoMemoryReclaim conservando memory/swap y comentarios."""
    text = ""
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8-sig") as f:
            text = f.read().replace("\r\n", "\n")
    for key in WSLCONFIG_MOVE_TO_WSL2:
        val = ini_get(text, "experimental", key)
        if val is not None:
            text = ini_remove(text, "experimental", key)
            if ini_get(text, "wsl2", key) is None:
                text = ini_set(text, "wsl2", key, val)
    for section, values in WSLCONFIG_SETTINGS.items():
        for k, v in values.items():
            text = ini_set(text, section, k, v)
    if is_dry_run:
        print(f"  [DRY-RUN] Se actualizaria {path}")
        return True
    with open(path, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(text)
    mem = ini_get(text, "wsl2", "memory") or "(sin limite fijado)"
    print(f"  [OK] .wslconfig: mirrored, dnsTunneling, vmIdleTimeout=10min (memory {mem} sin cambios).")
    return True


# --- GESTOR DEL ENTORNO LINUX / WSL ---
class LinuxEnvironmentManager:
    @staticmethod
    def user_files(home):
        """(ruta, contenido) de cada archivo de configuracion del usuario."""
        c = home / ".config"
        return [
            (c / "starship.toml", STARSHIP_PRO_CONFIG),
            (c / "eza" / "theme.yml", EZA_THEME_YAML),
            (c / "fastfetch" / "config.jsonc", FASTFETCH_CONFIG_JSONC),
            (home / ".blerc", BLERC_PRO_CONFIG),
            (home / ".vimrc", VIMRC_PRO_CONFIG),
            (home / ".vim" / "colors" / "onedark.vim", VIM_ONEDARK_THEME),
            (home / ".vim" / "after" / "syntax" / "python.vim", VIM_PYTHON_AFTER),
            (c / "micro" / "settings.json", MICRO_SETTINGS_JSON),
            (c / "micro" / "colorschemes" / "clay-slate.micro", MICRO_CLAY_SLATE_THEME),
            (c / "lazygit" / "config.yml", LAZYGIT_CONFIG_YML),
            (c / "glow" / "glow.yml", GLOW_CONFIG_YML.replace("@HOME@", str(home))),
            (c / "glow" / "clay-slate.json", GLOW_CLAY_SLATE_JSON),
            (c / "bat" / "themes" / "claude-code.tmTheme", BAT_CLAUDE_CODE_THEME),
            (c / "python" / "startup.py", PYTHON_STARTUP_PY),
            (home / ".tmux.conf", TMUX_CONF),
            (c / "btop" / "themes" / "clay-slate.theme", BTOP_CLAY_SLATE_THEME),
            (home / ".local" / "winbin" / "xdg-open", XDG_OPEN_WSL),
        ]

    @staticmethod
    def build_bashrc(existing):
        """Sustituye el bloque ALEXTEC (o lo anade) y asegura la linea de winbin antes de la guarda."""
        existing = existing.replace("\r\n", "\n")
        markers = [
            "# --- CYBERPUNK CONFIG ---",
            "# ==============================================================================\n#            ALEXTEC // STUDIO SLATE PRO",
            "# ==============================================================================\n#            CLAUDE CLAY // TERMINAL PROVISIONER SHELL ENVIRONMENT",
            "# ==============================================================================\n#            CLAUDE CLAY SHELL ENVIRONMENT",
        ]
        head, tail = existing, ""
        if BASHRC_END_MARKER in head:
            head, _, tail = head.partition(BASHRC_END_MARKER)
            tail = tail.strip()
        for m in markers:
            if m in head:
                head = head.split(m)[0].rstrip()

        # Linea de winbin: antes de la guarda interactiva (tambien la necesitan las shells no interactivas)
        if ".local/winbin" not in head:
            guard = re.search(r"^# If not running interactively.*$|^case \$- in", head, re.M)
            if guard:
                head = head[:guard.start()] + BASHRC_PATH_LINE + "\n" + head[guard.start():]
            else:
                head = BASHRC_PATH_LINE + "\n" + head
        # Sin guarda interactiva (p. ej. .bashrc vacio): el bloque no debe ejecutarse en scp/sftp
        if not re.search(r"^case \$- in|\[\[ \$- != \*i\* \]\] && return", head, re.M):
            head = head.rstrip() + "\n\n# If not running interactively, don't do anything\ncase $- in\n    *i*) ;;\n      *) return;;\nesac\n"

        out = head.rstrip() + "\n\n" + BASHRC_PRO_CONTENT.strip() + "\n" + BASHRC_END_MARKER + "\n"
        if tail:
            out += "\n" + tail + "\n"
        return out

    @staticmethod
    def _windows_user():
        user = os.environ.get("USER", "")
        if user and Path(f"/mnt/c/Users/{user}").is_dir():
            return user
        cmd = "/mnt/c/WINDOWS/system32/cmd.exe"
        if os.path.exists(cmd):
            try:
                out = subprocess.run([cmd, "/c", "echo %USERNAME%"], capture_output=True, text=True,
                                     timeout=10, cwd="/mnt/c").stdout.strip()
                if out and Path(f"/mnt/c/Users/{out}").is_dir():
                    return out
            except Exception:
                pass
        return user

    @staticmethod
    def deploy_winbin(home, is_dry_run=False):
        """Enlaza en ~/.local/winbin solo los .exe de Windows que se usan (Windows ya no esta en el PATH)."""
        if not Path("/mnt/c/WINDOWS").exists():
            print("  [i] Sin /mnt/c/WINDOWS (no es WSL): se omite ~/.local/winbin.")
            return
        winbin = home / ".local" / "winbin"
        user = LinuxEnvironmentManager._windows_user()
        targets = [t.format(user=user) for t in WINBIN_TARGETS]
        if is_dry_run:
            print(f"  [DRY-RUN] Se enlazarian en {winbin}: " + ", ".join(Path(t).name for t in targets if os.path.exists(t)))
            return
        winbin.mkdir(parents=True, exist_ok=True)
        linked = []
        for t in targets:
            if os.path.exists(t):
                link = winbin / Path(t).name
                if link.is_symlink() or link.exists():
                    link.unlink()
                link.symlink_to(t)
                linked.append(link.name)
        print("  [OK] ~/.local/winbin: " + ", ".join(linked) + " + xdg-open.")

    @staticmethod
    def configure_btop(home):
        conf = home / ".config" / "btop" / "btop.conf"
        conf.parent.mkdir(parents=True, exist_ok=True)
        text = conf.read_text(encoding="utf-8") if conf.exists() else ""
        if re.search(r"^color_theme\s*=", text, re.M):
            text = re.sub(r"^color_theme\s*=.*$", 'color_theme = "clay-slate"', text, flags=re.M)
        else:
            text = 'color_theme = "clay-slate"\n' + text
        if not re.search(r"^truecolor\s*=", text, re.M):
            text += "truecolor = true\n"
        conf.write_text(text, encoding="utf-8")

    @staticmethod
    def configure_git(is_dry_run=False):
        if not shutil.which("git"):
            print("  [i] git no esta instalado: se omite la configuracion de delta.")
            return
        if is_dry_run:
            print("  [DRY-RUN] Se configuraria delta (git diff) con el tema claude-code.")
            return
        for key, value in GIT_DELTA_CONFIG:
            subprocess.run(["git", "config", "--global", key, value], check=False)
        print("  [OK] git: delta con tema de codigo claude-code y fondos de diff Clay Slate.")

    @staticmethod
    def deploy_user_configs(is_dry_run=False):
        home = Path.home()
        files = LinuxEnvironmentManager.user_files(home)
        files_to_backup = [home / ".bashrc", home / ".gitconfig", home / ".config" / "btop" / "btop.conf"] + [p for p, _ in files]

        BackupEngine(is_dry_run=is_dry_run).create_backup(files_to_backup)

        if is_dry_run:
            for p, _ in files:
                print(f"  [DRY-RUN] Se escribiria {p}")
            print("  [DRY-RUN] Se actualizaria ~/.bashrc (bloque ALEXTEC + winbin en el PATH).")
            LinuxEnvironmentManager.deploy_winbin(home, is_dry_run=True)
            LinuxEnvironmentManager.configure_git(is_dry_run=True)
            return True

        # 1. Archivos de configuracion
        for path, content in files:
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
        (home / ".local" / "winbin" / "xdg-open").chmod(0o755)
        print(f"  [OK] {len(files)} archivos de configuracion desplegados (Clay Slate + codigo de Claude).")

        # 2. .bashrc
        bashrc_path = home / ".bashrc"
        existing = bashrc_path.read_text(encoding="utf-8", errors="ignore") if bashrc_path.exists() else ""
        with open(bashrc_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LinuxEnvironmentManager.build_bashrc(existing))
        print("  [OK] ~/.bashrc actualizado (bloque ALEXTEC V4.0 + winbin en el PATH).")

        # 3. Puente hacia Windows, btop, bat y git
        LinuxEnvironmentManager.deploy_winbin(home)
        LinuxEnvironmentManager.configure_btop(home)
        bat = shutil.which("batcat") or shutil.which("bat")
        if bat:
            subprocess.run([bat, "cache", "--build"], check=False, capture_output=True)
            print("  [OK] bat: cache reconstruida con el tema claude-code.")
        LinuxEnvironmentManager.configure_git()
        (home / "dev").mkdir(exist_ok=True)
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
    def configure_system(is_dry_run=False, wsl_conf="/etc/wsl.conf"):
        """(root) /etc/wsl.conf con appendWindowsPath=false y servicios de systemd."""
        print("\n[*] Configurando el sistema (wsl.conf y systemd)...", flush=True)
        if not Path("/proc/sys/fs/binfmt_misc/WSLInterop").exists() and not os.environ.get("WSL_DISTRO_NAME"):
            print("  [i] No es WSL: se omiten wsl.conf y los servicios.")
            return True
        # wsl.conf (se conservan comentarios y el resto de secciones)
        text = Path(wsl_conf).read_text(encoding="utf-8") if os.path.exists(wsl_conf) else ""
        new = text
        if (ini_get(new, "boot", "systemd") or "").lower() != "true":
            new = ini_set(new, "boot", "systemd", "true")
        if (ini_get(new, "interop", "appendWindowsPath") or "").lower() != "false":
            if "[interop]" not in new:
                new = new.rstrip("\n") + "\n\n[interop]\n" + \
                    "# No anadir las rutas de Windows al PATH: cada busqueda fallida recorre /mnt/c (9p, lento).\n" + \
                    "# Los ejecutables de Windows que se usan se enlazan en ~/.local/winbin (ver ~/.bashrc)\n"
            new = ini_set(new, "interop", "appendWindowsPath", "false", sep=" = ")
        if new != text:
            if is_dry_run:
                print(f"  [DRY-RUN] Se actualizaria {wsl_conf} (appendWindowsPath=false, systemd=true).")
            else:
                if os.path.exists(wsl_conf):
                    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                    shutil.copy2(wsl_conf, f"{wsl_conf}.bak-{stamp}")
                Path(wsl_conf).write_text(new, encoding="utf-8")
                print(f"  [OK] {wsl_conf}: appendWindowsPath=false (aplica tras 'wsl --shutdown').")
        else:
            print(f"  [OK] {wsl_conf} ya estaba configurado.")

        # systemd
        if not shutil.which("systemctl") or not Path("/run/systemd/system").exists():
            print("  [i] systemd no esta activo: se omiten los servicios.")
            return True

        def unit_exists(u):
            r = subprocess.run(["systemctl", "list-unit-files", u], capture_output=True, text=True)
            return u in r.stdout

        def enabled(u):
            return subprocess.run(["systemctl", "is-enabled", u], capture_output=True, text=True).stdout.strip()

        to_disable = [u for u in SYSTEMD_DISABLE if unit_exists(u) and enabled(u) == "enabled"]
        services, socket = SYSTEMD_DOCKER_ON_DEMAND
        docker = unit_exists(socket)
        if is_dry_run:
            print(f"  [DRY-RUN] Se desactivarian: {to_disable or 'nada'}" + ("; Docker bajo demanda" if docker else ""))
            return True
        if to_disable:
            subprocess.run(["systemctl", "disable", "--now"] + to_disable, check=False, capture_output=True)
            print(f"  [OK] Desactivados: {', '.join(to_disable)}.")
        if docker:
            on = [u for u in services if unit_exists(u) and enabled(u) == "enabled"]
            if on:
                subprocess.run(["systemctl", "disable"] + on, check=False, capture_output=True)
            subprocess.run(["systemctl", "enable", socket], check=False, capture_output=True)
            print("  [OK] Docker bajo demanda (docker.socket arranca el servicio al primer uso).")
        return True

    @staticmethod
    def ensure_packages(is_dry_run=False):
        print("\n[*] Verificando paquetes esenciales en Linux / WSL...", flush=True)
        has_bat = shutil.which("batcat") or shutil.which("bat")
        has_fd = shutil.which("fdfind") or shutil.which("fd")
        missing = []
        for cmd, apt_pkg in [("curl", "curl"), ("wget", "wget"), ("git", "git"), ("fzf", "fzf"),
                             ("zoxide", "zoxide"), ("btop", "btop"), ("rg", "ripgrep"), ("micro", "micro"),
                             ("tty-clock", "tty-clock"), ("cmatrix", "cmatrix"), ("vim", "vim"),
                             ("tmux", "tmux"), ("jq", "jq"), ("delta", "git-delta"), ("gh", "gh"),
                             ("xz", "xz-utils")]:
            if not shutil.which(cmd):
                missing.append(apt_pkg)
        if not has_bat:
            missing.append("bat")
        if not has_fd:
            missing.append("fd-find")
        extra = [t for t in ("eza", "starship", "fastfetch", "glow", "lazygit") if not shutil.which(t)]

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

        # eza / fastfetch / glow: repositorio de la distro, con alternativa oficial si no existe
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
        if "lazygit" in extra and subprocess.run(root + ["apt-get", "install", "-y", "lazygit"], check=False, env=env).returncode != 0:
            # Ultima version oficial desde GitHub (binario unico en /usr/local/bin)
            lg_script = (
                "set -e; ARCH=$(uname -m); case \"$ARCH\" in aarch64) ARCH=arm64;; esac; "
                "V=$(curl -fsSL https://api.github.com/repos/jesseduffield/lazygit/releases/latest | grep -Po '\"tag_name\": *\"v\\K[^\"]*'); "
                "T=$(mktemp -d); curl -fsSL \"https://github.com/jesseduffield/lazygit/releases/download/v${V}/lazygit_${V}_Linux_${ARCH}.tar.gz\" | tar xz -C \"$T\" lazygit; "
                "install \"$T/lazygit\" /usr/local/bin/lazygit; rm -rf \"$T\""
            )
            if subprocess.run(root + ["bash", "-c", lg_script], check=False, env=env).returncode != 0:
                failed.append("lazygit")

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


# --- INSTALACION PRINCIPAL ---
def install_windows(use_acrylic=False, is_dry_run=False):
    print("\n" + "="*70)
    print(" [1/2] CONFIGURANDO WINDOWS (TERMINAL Y .wslconfig) // CLAY SLATE")
    print("="*70)

    distro = _detect_ubuntu_distro()
    wt_settings = WindowsTerminalManager.get_settings_path()
    wslconfig = os.path.join(os.path.expanduser("~"), ".wslconfig")
    backup_engine = BackupEngine(is_dry_run=is_dry_run)
    backup_engine.create_backup([p for p in (wt_settings, wslconfig) if p])
    if wt_settings:
        WindowsTerminalManager.configure_profile(wt_settings, use_acrylic=use_acrylic, is_dry_run=is_dry_run, distro=distro)
    else:
        print("  [!] No se encontro settings.json de Windows Terminal.")
    configure_wslconfig(wslconfig, is_dry_run=is_dry_run)

    print("\n" + "="*70)
    print(" [2/2] DESPLEGANDO ENTORNO DENTRO DE WSL (UBUNTU)")
    print("="*70)

    script_path_linux = _windows_to_wsl_path(os.path.abspath(__file__), distro)
    dry = ["--dry-run"] if is_dry_run else []

    # Paquetes y sistema como root (wsl -u root no pide contrasena)
    print(f"  [*] Paquetes y sistema en WSL como root ({distro})...")
    subprocess.run(["wsl.exe", "-d", distro, "-u", "root", "python3", script_path_linux, "--packages-only"] + dry, check=False)
    subprocess.run(["wsl.exe", "-d", distro, "-u", "root", "python3", script_path_linux, "--system-only"] + dry, check=False)

    print(f"  [*] Invocando aprovisionamiento del usuario en WSL ({script_path_linux})...")
    res = subprocess.run(["wsl.exe", "-d", distro, "python3", script_path_linux, "--wsl", "--skip-packages", "--skip-system"] + dry, check=False)
    if res.returncode != 0:
        print(f"\n[!] El aprovisionamiento dentro de WSL fallo (codigo {res.returncode}). Revisa los mensajes anteriores.")
        return False

    if is_dry_run:
        print("\n[*] Simulacion terminada: no se ha modificado ningun archivo.")
        return True
    print("\n🚀 ¡Instalacion Studio Pro (Clay Slate) completada!")
    print("   1. Windows Terminal: perfil 'Ubuntu' en Clay Slate y copiar/pegar con Ctrl+Shift+C/V.")
    print("   2. Para aplicar .wslconfig y /etc/wsl.conf cierra las pestanas de Ubuntu y ejecuta:  wsl --shutdown")
    print("   3. Abre una pestana nueva y comprueba:  echo $COLORTERM   (debe decir truecolor)")
    print("   4. Para revertir:  python setup_terminal_pro.py --rollback\n")
    return True


def install_linux_wsl(is_dry_run=False, skip_packages=False, skip_system=False):
    print("\n" + "="*70)
    print(" APROVISIONANDO ENTORNO STUDIO PRO EN LINUX / WSL")
    print("="*70)
    if not skip_packages:
        LinuxEnvironmentManager.ensure_packages(is_dry_run=is_dry_run)
    if not skip_system:
        if os.geteuid() == 0:
            LinuxEnvironmentManager.configure_system(is_dry_run=is_dry_run)
        else:
            root = LinuxEnvironmentManager._root_prefix()
            if root is None:
                print("  [!] Sin permisos de root: ejecuta 'sudo python3 setup_terminal_pro.py --system-only'.")
            else:
                subprocess.run(root + [sys.executable, os.path.abspath(__file__), "--system-only"] +
                               (["--dry-run"] if is_dry_run else []), check=False)
    LinuxEnvironmentManager.ensure_blesh(is_dry_run=is_dry_run)
    LinuxEnvironmentManager.deploy_user_configs(is_dry_run=is_dry_run)
    if is_dry_run:
        print("\n[*] Simulacion terminada en Linux / WSL: no se ha modificado ningun archivo.")
        return
    print("\n🚀 Entorno Studio Pro (Clay Slate) configurado con exito en Linux / WSL.")
    print("   Abre una pestana nueva para cargarlo (wsl.conf necesita 'wsl --shutdown' desde Windows).")


HELP_TEXT = """Uso: python setup_terminal_pro.py [opciones]

  (sin opciones)        Instala la edicion Studio Pro
  --dry-run             Muestra lo que haria sin modificar nada
  --acrylic             Perfil translucido en Windows Terminal
  --skip-packages       No instala paquetes (Linux / WSL)
  --skip-system         No toca la configuracion del sistema (Linux / WSL)
  --rollback            Restaura la ultima copia de seguridad
  --rollback-original   Restaura la configuracion original
  -h, --help            Muestra esta ayuda y sale
"""


def main():
    if "-h" in sys.argv or "--help" in sys.argv:
        print(HELP_TEXT)
        return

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

    is_dry_run = "--dry-run" in sys.argv

    if "--packages-only" in sys.argv or "--system-only" in sys.argv:
        if IS_WINDOWS:
            print("[!] --packages-only y --system-only solo se usan dentro de Linux / WSL.")
            sys.exit(1)
        if "--packages-only" in sys.argv:
            sys.exit(0 if LinuxEnvironmentManager.ensure_packages(is_dry_run=is_dry_run) else 1)
        if os.geteuid() != 0:
            print("[!] --system-only necesita root: sudo python3 setup_terminal_pro.py --system-only")
            sys.exit(1)
        sys.exit(0 if LinuxEnvironmentManager.configure_system(is_dry_run=is_dry_run) else 1)

    # Opaco por defecto; --solid se sigue aceptando (era la opcion de la v4) y gana a --acrylic
    use_acrylic = "--acrylic" in sys.argv and "--solid" not in sys.argv

    if is_dry_run:
        print("\n[*] MODO SIMULACION ACTIVO (--dry-run). Ningun archivo sera modificado.\n")

    if IS_WINDOWS:
        # En Windows siempre se aprovisiona via WSL
        ok = install_windows(use_acrylic=use_acrylic, is_dry_run=is_dry_run)
        sys.exit(0 if ok else 1)
    install_linux_wsl(is_dry_run=is_dry_run, skip_packages="--skip-packages" in sys.argv,
                      skip_system="--skip-system" in sys.argv)


if __name__ == "__main__":
    main()
