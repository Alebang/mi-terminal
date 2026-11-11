# ⚡ Manual Definitivo de Referencia: Super Terminal Cyberpunk (V3 Pro & V3.1 Aesthetic)

> [!NOTE]
> Esta guía documenta la arquitectura completa del ecosistema Cyberpunk Netrunner para terminales modernas. Diseñado para maximizar la productividad, velocidad de tecleo sin latencia, telemetría visual inmersiva y estética retro-futurista de alta densidad de información.
> Centralizado en los scripts maestros [setup_terminal_V3.py](./setup_terminal_V3.py), [setup_terminal_v3_1.py](./setup_terminal_v3_1.py) y la edición para servidores remotos [setup_terminal_gcloud.py](./setup_terminal_gcloud.py).

---

## 📑 Índice de Navegación Rápida
1. [El Núcleo Gráfico (Ventana, Fuente, Ligaduras y Fondo)](#1-el-núcleo-gráfico-ventana-fuente-ligaduras-y-fondo)
2. [El Bootloader Animado y Telemetría de Inicio](#2-el-bootloader-animado-y-telemetría-de-inicio)
3. [El Prompt Cyber-Deck (Starship)](#3-el-prompt-cyber-deck-starship)
4. [La Línea de Comandos Inteligente (ble.sh)](#4-la-línea-de-comandos-inteligente-blesh)
5. [Exploración y Búsqueda Interactiva (FZF + eza + batcat)](#5-exploración-y-búsqueda-interactiva-fzf--eza--batcat)
6. [Navegación Ultrarrápida de Directorios (zoxide)](#6-navegación-ultrarrápida-de-directorios-zoxide)
7. [Visualización y Edición de Código (batcat + micro + glow)](#7-visualización-y-edición-de-código-batcat--micro--glow)
8. [Control de Versiones Visual (lazygit + delta)](#8-control-de-versiones-visual-lazygit--delta)
9. [Multiplexación y Persistencia de Sesiones (tmux Cyberpunk HUD)](#9-multiplexación-y-persistencia-de-sesiones-tmux-cyberpunk-hud)
10. [Gestión de Contenedores Visual (lazydocker)](#10-gestión-de-contenedores-visual-lazydocker)
11. [Coloreador Universal del Sistema (GRC)](#11-coloreador-universal-del-sistema-grc)
12. [Arsenal de Superpoderes y Utilidades Pro](#12-arsenal-de-superpoderes-y-utilidades-pro)
13. [Lanzador Universal de Aplicaciones de Windows (`app`)](#13-lanzador-universal-de-aplicaciones-de-windows-app)
14. [Puente de Portapapeles e Interoperabilidad Windows-WSL](#14-puente-de-portapapeles-e-interoperabilidad-windows-wsl)
15. [Edición Especial Cloud / Servidores Remotos (Google Cloud Debian 13)](#15-edición-especial-cloud--servidores-remotos-google-cloud-debian-13)
16. [Edición Especial Turbo / Linux-First (Rendimiento Extremo & Portátiles)](#16-edición-especial-turbo--linux-first-rendimiento-extremo--portátiles)
17. [Modos Cyberpunk y Widgets de Ambiente (Matrix & Relojes)](#17-modos-cyberpunk-y-widgets-de-ambiente-matrix--relojes)
18. [Tabla Resumen de Comandos y Atajos](#18-tabla-resumen-de-comandos-y-atajos)
19. [Instalación Segura: Copias de Seguridad y Reinstalación](#19-instalación-segura-copias-de-seguridad-y-reinstalación)

---

## 1. El Núcleo Gráfico (Ventana, Fuente, Ligaduras y Fondo)

Tu terminal no utiliza la configuración por defecto de Windows; está ajustada para renderizado TrueColor de 24 bits:

* **Dimensiones calibradas al píxel:** Fijada en **128 columnas $\times$ 32 filas**. Este ajuste matemático garantiza que el bootloader animado, el Fastfetch extendido con doble GPU y fecha, y el prompt de dos líneas queden encajados exactamente de arriba a abajo: **cero scroll hacia arriba y cero líneas vacías sobrantes por abajo**.
* **Tipografía:** **`JetBrainsMono Nerd Font`** (Regular, Bold, Italic, Bold Italic).
  * Soporta más de **10.000 iconos y glifos** (logos de lenguajes, carpetas, ramas Git, indicadores de sistema).
  * **Ligaduras de código activas (`"calt": 1`):** Combina operadores matemáticos y flechas en caracteres tipográficos continuos:
    * `!=` se muestra como `≠`
    * `==` se muestra como `⩵`
    * `===` se muestra como `⩶`
    * `->` se muestra como `→`
    * `=>` se muestra como `⇒`
    * `>=` y `<=` se muestran como `≥` y `≤`
* **Fondo y Contraste:** 
  * Fondo negro/púrpura profundo sólido (`#08090F`) con opacidad al 100% y `"adjustIndistinguishableColors": "always"` (evita que textos oscuros se pierdan en el fondo).
  * Imagen/GIF de fondo: Enlazado dinámicamente a `lofi_city_skyline.gif` con alineación en la esquina inferior derecha (`bottomRight`) y opacidad suave al 25% (`0.25`), manteniendo el contraste óptimo del texto.
* **Cursor Cyberpunk:** Bloque sólido (`filledBox`) en color verde neón pulsante (`#00ff9f`).
* **Sonidos y Notificaciones:** `bellStyle: ["audible", "taskbar"]` activado para avisar cuando un proceso largo en segundo plano finaliza.

---

## 2. El Bootloader Animado y Telemetría de Inicio

Cada vez que abres una pestaña principal de terminal, se ejecuta la secuencia de arranque en menos de 150 milisegundos con efecto *typewriter* (máquina de escribir sci-fi):

```text
┌── [ ALEXTEC // NEURAL_LINK BOOT V3.1 ] ──────────────────────────────────
├── ⚡ KERNEL: 6.6.87.2-WSL2
├── ⚡ SYSTEMD: ACTIVE // ICE_FIREWALL: ARMED
├── 🌐 NET_NODE: 172.22.222.106 // SECURITY: ENCRYPTED
└── ⚡ DECK: READY
```

1. **Banner Animado Typewriter:** Las líneas de diagnóstico se dibujan secuencialmente con un sutil retardo de 35ms, comprobando Kernel WSL2, Systemd, Firewall e IP del nodo.
2. **Supresión del MOTD (`~/.hushlogin`):** Archivo silencioso que elimina el texto genérico de bienvenida de Ubuntu para un arranque limpio e instantáneo.
3. **Logotipo Oni / Netrunner:** Arte ASCII con el nombre de usuario estilizado en degradado cian y rojo.
4. **Fastfetch 2.0 (Telemetría de Hardware compilada en C):**
   * Detecta automáticamente tu procesador **i9-13900K (32 hilos)** y ambas GPUs (**RTX 4080** dedicada + **Intel UHD 770** integrada).
   * Barras de progreso compactas HUD de 12 segmentos (`[ ■■□□□□□□□□□□ ]`) para **RAM, Swap y Disco**.
   * Módulo de fecha y hora (`󰃰 Date`) con separador decorativo `━`.
5. **Mensaje de Estado Netrunner:** Frase aleatoria del sistema sobre el estado del enlace neuronal.

---

## 3. El Prompt Cyber-Deck (Starship)

La barra de comandos utiliza el motor **Starship**, unificado en una cápsula continua estilo *powerline pill* sin artefactos visuales:

```text
╭─ 󰕈 ALEXTEC // NET_OS  📁 LOC:PrograVisual │  main │ ⏳ 1 │ ⏱ 2.4s 
╰─ 󰒋 CYBER_DECK ──⚡LINK:ACTIVE ❯ 
```

### Elementos del Prompt:
| Componente | Apariencia | ¿Qué indica? |
| :--- | :--- | :--- |
| **Insignia Deck** | ` 󰕈 ALEXTEC // NET_OS ` | Identificador de entorno de tu máquina en rojo neón. |
| **Directorio** | `📁 LOC:carpeta` | Tu ubicación actual en cian sobre fondo `#1a102f`. |
| **Rama Git** | ` main` | Nombre de la rama activa del repositorio en púrpura. |
| **Estado Git** | `+1`, `!2`, `?3` | Contador exacto de archivos modificados, en stage o untracked. |
| **Trabajos Background** | `⏳ 1` | **Nuevo:** Muestra el número de procesos corriendo en segundo plano en la sesión actual. |
| **Entornos Python** | ` venv` | **Nuevo:** Se activa automáticamente en amarillo neón solo cuando hay un virtualenv o conda activo. |
| **Runtimes de Código** | `󰎙 node` / `🦀 rust` / ` go` / ` c++` | Detecta los lenguajes del proyecto y muestra su versión. |
| **Cronómetro** | `⏱ 3.2s` | Aparece en amarillo únicamente si el último comando tardó más de 2 segundos. |
| **Puntero de Entrada** | `⚡LINK:ACTIVE ❯` | Verde neón (`#00ff9f`). Si un comando falla, conmuta automáticamente a `⚠ ERROR:DETECTED ❯` en rojo con el código de error `[✖ CODE: 127]`. |

---

## 4. La Línea de Comandos Inteligente (ble.sh)

`ble.sh` (*Bash Line Editor*) transforma la shell estándar en una experiencia con autocompletado y resaltado de sintaxis en tiempo real a 60 FPS:

```mermaid
flowchart LR
    A["Escribiendo en consola..."] --> B{"¿Es comando válido?"}
    B -->|Sí: ejecutable o alias| C["Verde Neón #00ff9f"]
    B -->|Sí: comando interno cd, echo| D["Cyan Brillante #00f0ff"]
    B -->|No: error sintáctico| E["Fucsia Alerta #ffffff sobre #ff0055"]
```

* **Color en curso de escritura:** Color neutro mientras escribes para evitar distracciones.
* **Comandos válidos:** En **verde neón (`#00ff9f`)** en cuanto se confirma que el ejecutable, alias o función existe.
* **Comandos integrados:** `cd`, `echo`, `export`, `type` en **cyan brillante (`#00f0ff`)**.
* **Errores de sintaxis:** Resaltado en **blanco sobre fucsia neón (`#ff0055`)**.
* **Sugerencias de autocompletado:** Texto fantasmal en gris que puedes autocompletar pulsando **Flecha Derecha ($\rightarrow$)**.
* **Optimización de latencia cero:** Desactivada la búsqueda en disco de Windows durante el tecleo para asegurar una respuesta instantánea.

---

## 5. Exploración y Búsqueda Interactiva (FZF + eza + batcat)

FZF (*Fuzzy Finder*) está supercargado con previsualizaciones en vivo y la paleta Cyberpunk.

```mermaid
flowchart LR
    A["Atajo en Terminal"] --> B{"¿Qué buscas?"}
    B -->|Ctrl + R| C["Historial de Comandos con FZF"]
    B -->|Ctrl + T| D["Archivos + Previsualización con batcat"]
    B -->|Alt + C| E["Directorios + Previsualización con eza --tree"]
```

### Atajos globales de búsqueda:
* **`Ctrl + R` (Búsqueda difusa en el Historial):**
  * Abre una ventana emergente interactiva con todo tu historial de comandos.
  * Escribe cualquier fragmento; FZF lo encontrará al instante.
  * Usa las flechas $\uparrow$ / $\downarrow$ y pulsa **`Enter`** para seleccionarlo.
* **`Ctrl + T` (Buscador difuso de Archivos con Preview en vivo):**
  * Selector interactivo de archivos en la carpeta actual y subcarpetas.
  * **A la derecha se abre una ventana con `batcat`** mostrando el contenido del archivo con números de línea antes de seleccionarlo.
* **`Alt + C` (Buscador difuso de Carpetas con Tree en vivo):**
  * Selector interactivo de directorios.
  * **A la derecha se abre `eza --tree`** mostrando el árbol de carpetas en vivo.
  * Pulsa **`Enter`** y harás `cd` instantáneamente a esa carpeta.

### `EZA_COLORS` — Clasificación por degradados (+40 extensiones):
El comando `ls` (alias de `eza --icons`) categoriza visualmente cada formato:
* **Scripts:** `.sh`, `.bash`, `.zsh` en **Cyan neón**.
* **Código Fuente:** `.py`, `.js`, `.jsx` en **Amarillo**; `.ts`, `.tsx` en **Cyan**; `.rs` (Rust) en **Naranja 208**; `.go` en **Azul 39**; `.c`, `.cpp` en **Azul claro 75**; `.java` en **Rosa 167**.
* **Datos y Configuración:** `.json`, `.toml`, `.yaml`, `.yml`, `.xml`, `.ini`, `.env` en **Amarillo**.
* **Documentación:** `.md` en **Verde**, `.txt` en **Blanco tenue**, `.log` en **Gris 90**.
* **Bases de Datos:** `.sql`, `.db` en **Dorado 222**.
* **Comprimidos:** `.zip`, `.tar`, `.gz`, `.xz`, `.bz2`, `.7z`, `.rar`, `.deb` en **Rojo brillante**.
* **Imágenes y Multimedia:** `.png`, `.jpg`, `.svg`, `.webp`, `.mp4`, `.mp3`, `.wav` en **Púrpura y Violeta 141**.
* **Documentos Ofimáticos:** `.pdf` en **Rojo**, `.doc`, `.docx` en **Azul**, `.xls` en **Verde**, `.pptx` en **Naranja**.

---

## 6. Navegación Ultrarrápida de Directorios (zoxide)

Olvídate de escribir rutas largas como `cd /mnt/e/Archivos/Mi\ terminal`.

* **Comando:** `z <nombre_carpeta>`
* **Cómo funciona:** `zoxide` memoriza tus carpetas habituales por un algoritmo de frecuencia y recencia (*frecency*).
* **Ejemplos prácticos:**
  ```bash
  z terminal     # Salta automáticamente a E:\Archivos\Mi terminal
  z progra       # Salta a tu carpeta de proyectos PrograVisual
  z doc          # Salta a Documentos
  ```
* **Navegación rápida de retroceso:**
  * `..` $\rightarrow$ Sube 1 nivel (`cd ..`)
  * `...` $\rightarrow$ Sube 2 niveles (`cd ../..`)
  * `....` $\rightarrow$ Sube 3 niveles (`cd ../../..`)
  * `mnt` $\rightarrow$ Salto directo a la raíz de discos de Windows (`cd /mnt`)
* **Directorio por defecto:**
  * Al iniciar sesión o abrir una pestaña nueva, te sitúa directamente en `/mnt` para acceder al 100% de tus discos Windows (`c/`, `d/`, `e/`).

---

## 7. Visualización y Edición de Código (batcat + micro + glow)

### 1. `batcat` (El sustituto moderno de `cat`)
* **Uso:** `cat archivo.py` o `batcat archivo.json`
* **Características:** Resaltado sintáctico TrueColor con tema Dracula, números de línea, integración con Git (muestra barras verdes `+` o rojas `-` en el margen izquierdo indicando cambios en tiempo real).
* **Manuales man:** Las páginas de manual (`man grep`, `man tar`) se formatean automáticamente a todo color con `batcat`.

### 2. `micro` (El editor de consola definitivo)
* **Uso:** `nano archivo.py` o `micro archivo.py`
* **Control total con ratón:** Haz clic para mover el cursor, selecciona texto arrastrando y usa la rueda del ratón para hacer scroll suave.
* **Atajos universales:** `Ctrl + S` guardar, `Ctrl + Q` salir, `Ctrl + Z` deshacer, `Ctrl + F` buscar, `Ctrl + C` copiar, `Ctrl + V` pegar.
* **Tema:** Colorscheme Cyberpunk nativo (`cyberpunk.micro`) integrado.

### 3. `glow` (Visor de documentación Markdown)
* **Uso:** `md README.md` o `glow README.md`
* Renderiza documentos Markdown directamente en la terminal con tablas formateadas, bloques de código coloreados y encabezados destacados.

---

## 8. Control de Versiones Visual (lazygit + delta)

### 1. `lazygit` (Panel de control Git interactivo)
* **Comando:** `lg`
* TUI interactivo completo dividido en 5 paneles:
  1. **Files:** Archivos modificados (pulsa `Espacio` para stage/unstage, `c` para commit).
  2. **Branches:** Ramas locales y remotas (pulsa `Espacio` para checkout, `n` para nueva rama).
  3. **Commits:** Historial de commits (pulsa `Enter` para ver qué archivos cambiaron en ese commit).
  4. **Stash:** Entradas guardadas en el stash.
  5. **Diff Viewer:** Panel derecho con previsualización del diff del archivo seleccionado.

### 2. `git-delta` (Diferencias de código sintácticas)
* Modifica los comandos estándar de Git (`git diff`, `git show`, `git log -p`) para mostrar diffs con fondo oscuro, números de línea alineados y resaltado sintáctico palabra por palabra.

---

## 9. Multiplexación y Persistencia de Sesiones (tmux Cyberpunk HUD)

`tmux` divide tu terminal en paneles múltiples y mantiene tus procesos vivos aunque cierres Windows Terminal o se apague el monitor.

* **Iniciar sesión:** `tmux new -s mi_sesion`
* **Reconectar:** `tmux attach -t mi_sesion` (o `tmux a`)
* **Listar sesiones vivas:** `tmux ls`
* **Desacoplar sesión:** `Ctrl + B` y luego `d` (la sesión sigue corriendo en background).

### Atajos de División y Navegación:
* **División Vertical:** `Ctrl + B` y luego `|`
* **División Horizontal:** `Ctrl + B` y luego `-`
* **Navegación Rápida entre Paneles (Sin Prefijo):**
  * `Alt + Flecha Izquierda` $\rightarrow$ Moverse al panel izquierdo.
  * `Alt + Flecha Derecha` $\rightarrow$ Moverse al panel derecho.
  * `Alt + Flecha Arriba` $\rightarrow$ Moverse al panel superior.
  * `Alt + Flecha Abajo` $\rightarrow$ Moverse al panel inferior.
* **Cerrar panel actual:** `Ctrl + D` o escribir `exit`.
* **Control con Ratón:** Puedes hacer clic en cualquier panel para activarlo o arrastrar los bordes con el ratón para redimensionarlos.

---

## 10. Gestión de Contenedores Visual (lazydocker)

* **Comando:** `lzd` o `lazydocker`
* Panel de control interactivo para Docker: monitoriza contenedores en ejecución, logs en tiempo real, consumo de CPU/RAM, imágenes y volúmenes.

---

## 11. Coloreador Universal del Sistema (GRC)

`GRC` (*Generic Colouriser*) intercepta las salidas planas en blanco y negro de los comandos tradicionales de Unix y les inyecta colores Cyberpunk:

| Comando | Mejora Visual con GRC |
| :--- | :--- |
| `ping <host>` | Tiempos de respuesta ms en verde/amarillo/rojo según latencia, IPs en cian. |
| `traceroute <host>` | Saltos de red y tiempos formateados por columnas de color. |
| `ps` | PIDs en amarillo, nombres de procesos en cian, estados en verde. |
| `netstat` | Puertos a la escucha en verde neón, conexiones activas destacadas. |
| `diff arch1 arch2` | Líneas añadidas en verde neón, eliminadas en rojo alerta. |
| `make` / `gcc` / `g++` | Errores de compilación en rojo brillante, warnings en amarillo, archivos en cian. |
| `dig <dominio>` | Registros DNS (A, CNAME, MX) formateados y coloreados. |
| `mount` | Dispositivos y puntos de montaje clasificados por color. |
| `tail` / `head` | Registros y logs con resaltado de timestamps, warnings y errores. |

---

## 12. Arsenal de Superpoderes y Utilidades Pro

Funciones avanzadas integradas directamente en tu entorno:

### `weather [ciudad]` (Telemetría Meteorológica)
* **Uso:** `weather` (ubicación actual) o `weather Madrid`, `weather Tokio`.
* Consulta el radar meteorológico mundial adaptado dinámicamente al ancho de tu ventana (128 columnas) con colores Cyberpunk y gradientes térmicos.

### `cheat <comando>` & `tldr <comando>` (Chuletas al vuelo)
* **Uso:** `cheat tar`, `cheat git`, `cheat docker`, `cheat curl` (o directamente `tldr <comando>`).
* Consulta la base de conocimientos de `cheat.sh` con sintaxis bash formateada en `batcat`.
* **Blindaje Offline:** Si el servidor remoto de `cheat.sh` no responde, conmuta automáticamente a la base de datos local y offline de **`tldr`** (tealdeer).

### `fkill` (Matador de procesos interactivo con FZF)
* **Uso:** `fkill`
* Abre un buscador difuso de procesos. Escribe el nombre, pulsa `Tab` para seleccionar varios y `Enter` para cerrarlos limpiamente.

### `extract <archivo>` (Descompresor universal multi-formato)
* **Uso:** `extract archivo.tar.gz`, `extract backup.zip`, `extract datos.7z`, `extract paquete.xz`
* Detecta automáticamente la extensión (`.zip`, `.tar.gz`, `.rar`, `.7z`, `.bz2`, `.xz`, etc.) y ejecuta la herramienta adecuada (`7z`, `tar`, `unzip`) sin memorizar flags.

### `mkcd <directorio>` (Crear y entrar)
* **Uso:** `mkcd mi_nuevo_proyecto`
* Crea la carpeta (con `-p` para subcarpetas intermedias) y entra en ella en un solo paso.

### `clean-ram` (Liberador de memoria WSL)
* **Uso:** `clean-ram`
* Sincroniza escrituras en disco y vacía la memoria caché inactiva (`drop_caches=3`), devolviéndole la memoria RAM a Windows inmediatamente.

### `ports` (Monitor de puertos y sockets)
* **Uso:** `ports`
* Muestra qué servidores, bases de datos o servicios web están escuchando en tu máquina mediante `ss -tulpn`.

### `myip` (IPs de red)
* **Uso:** `myip`
* Muestra tus interfaces y direcciones IP activas en formato de una sola línea (`ip -br a`).

### `update` & `cls`
* `update` $\rightarrow$ `sudo apt update && sudo apt upgrade -y`
* `cls` $\rightarrow$ `clear`

---

## 13. Lanzador Universal de Aplicaciones de Windows (`app`)

Desde tu consola de WSL puedes abrir cualquier programa de Windows sin tocar el menú de inicio ni usar el ratón:

* **Sintaxis:** `app <nombre_aplicacion> [argumentos / rutas / urls]`
* **Escribe solo `app`** para ver el panel de ayuda:

```text
┌── [ ALEXTEC // UNIVERSAL APP LAUNCHER V3 ] ───────────────────────────
💻 Desarrollo:   code, vscode, terminal, github, obsidian, notion
🌐 Navegadores:  chrome, brave, firefox, edge, opera
💬 Comunicacion: discord, spotify, telegram, whatsapp, slack
🎮 Gaming:       steam, epic, valorant, riot
⚙  Sistema:      taskmgr, config, calc, notepad, paint, explorer
└── Uso: app <nombre_app> [argumentos / rutas / urls]
```

### Ejemplos destacados:
* **VS Code:**
  ```bash
  app code .                 # Abre la carpeta actual en VS Code
  app code archivo.py        # Abre un archivo específico
  ```
* **Spotify:**
  ```bash
  app spotify                # Abre Spotify
  app spotify synthwave      # Busca y reproduce directamente canciones de Synthwave
  ```
* **Navegadores y URLs:**
  ```bash
  app chrome https://github.com
  app brave https://chat.google.com
  ```
* **Utilidades del Sistema:**
  ```bash
  app taskmgr                # Administrador de tareas de Windows
  app config                 # Configuración de Windows
  app calc                   # Calculadora
  ```
* **Juegos:**
  ```bash
  app valorant               # Lanza Valorant con su cliente de Riot
  app steam                  # Lanza Steam
  ```

---

## 14. Puente de Portapapeles e Interoperabilidad Windows-WSL

* **Copiar al portapapeles de Windows:**
  ```bash
  cat id_rsa.pub | copy      # Copia tu clave pública directamente al portapapeles
  myip | copy                # Copia tu IP interna
  ```
* **Abrir explorador de archivos en la carpeta actual:**
  ```bash
  open .                     # Abre el Explorador de Windows en tu directorio de WSL
  open archivo.pdf           # Abre el archivo con su programa predeterminado en Windows
  ```

---

## 15. Edición Especial Cloud / Servidores Remotos (Google Cloud Debian 13)

El script [setup_terminal_gcloud.py](./setup_terminal_gcloud.py) adapta toda esta experiencia a servidores remotos en la nube (como instancias Debian 13 Trixie en Google Cloud Platform):

* **Aislamiento Cloud:** Elimina dependencias de Windows Terminal, fuentes locales o portapapeles de Windows que no tienen sentido en un servidor headless.
* **Banner Orbital:** Telemetría adaptada con nodo orbital remoto y detección de IP pública/privada.
* **Herramientas de Servidor:** `7zip`, `btop`, `micro`, `fzf`, `zoxide`, `batcat`, `eza`, `ripgrep`, `build-essential`.
* **Alias `fd` nativo:** Crea automáticamente el alias de compatibilidad `alias fd='fdfind'` en Debian.
* **FZF Completion activada:** Habilita el autocompletado difuso con `**<Tab>` cargando los scripts oficiales de `/usr/share/doc/fzf/examples/`.
* **Instalación en 1 comando en la nube:**
  ```bash
  python3 setup_terminal_gcloud.py
  ```

---

## 16. Edición Especial Turbo / Linux-First (Rendimiento Extremo & Portátiles)

El instalador [terminal_turbo.py](./terminal_turbo.py) adapta la configuración para eliminar cualquier cuello de botella de I/O provocado por el puente 9P de WSL2 en equipos portátiles o cuando se busca la experiencia pura y de máxima velocidad de una terminal Linux:

* **Filosofía Linux-First (`$HOME` en ext4):** A diferencia de configuraciones que fuerzan el inicio en `/mnt/c`, la edición Turbo te sitúa de forma predeterminada en tu `$HOME` de Linux (`~`). Esto desata la velocidad nativa del SSD en ext4 (hasta 200 veces más rápido en operaciones con `git`, compilación y Node/Python), permisos POSIX reales y compatibilidad total con Docker.
* **Prompt Zero-Latency (de ~700 ms a < 20 ms):**
  * Desactiva el cálculo exhaustivo de `git_status` sobre discos montados de Windows, conservando la rama Git activa (`git_branch`) en color púrpura neón de forma instantánea (< 1 ms).
  * Fija `truncate_to_repo = false` en `[directory]` para evitar rastreos recursivos del árbol hacia arriba a través de 9P.
  * Desactiva el escaneo en segundo plano de archivos de compilación (`Makefile`, `CMakeLists.txt`, `package.json`) al cambiar de carpeta.
* **Secuencia de Arranque Instantánea (~300 ms):** Reemplaza las pausas del bucle `sleep` del banner Cyberpunk por un volcado de memoria directo con `printf`, imprimiendo la estética y telemetría de forma atómica en menos de 1 milisegundo.
* **Caché Avanzada de Git en WSL:** Activa automáticamente `core.preloadindex = true` y `core.fscache = true` para acelerar drásticamente los comandos de Git manuales ejecutados en discos de Windows.
* **Puentes de Integración con Windows:**
  * `cdw`: Navega instantáneamente a la carpeta de usuario de Windows (`/mnt/c/Users/$USER`).
  * `cdd`: Accede a las Descargas de Windows (`Downloads`).
  * `cdp`: Salta a tus proyectos de GitHub en Windows (`Documents/GitHub`).
  * `opgx`: Lanza el navegador Opera GX directamente desde la consola.

---

## 17. Modos Cyberpunk y Widgets de Ambiente (Matrix & Relojes)

Widgets de ambiente calibrados a velocidad moderada (`-u 3`) y adaptados a la paleta de colores:

| Comando | Función | Estilo Visual |
| :--- | :--- | :--- |
| `matrix` | Lluvia digital de código estilo Cyberpunk. | **Cyan neón** (`-u 7 -C cyan`) |
| `matrix-pink` | Lluvia digital de código. | **Rosa neón** (`-u 7 -C red`) |
| `netrunner` | Lluvia digital estilo Netrunner. | **Púrpura neón** (`-u 7 -C magenta`) |
| `clock` | Reloj digital gigante en consola. | **Cyan neón** (`-C 6`) |
| `clock-pink` | Reloj digital gigante en consola. | **Fucsia neón** (`-C 1`) |
| `clock-purple` | Reloj digital gigante en consola. | **Púrpura neón** (`-C 5`) |

*(Para salir de cualquiera de ellos en cualquier momento, pulsa `Ctrl + C` o `q`).*

---

## 18. Tabla Resumen de Comandos y Atajos

| Categoría | Atajo / Comando | Acción |
| :--- | :--- | :--- |
| **Multiplexor** | `tmux new -s <nom>` | Inicia una sesión persistente protegida contra desconexiones. |
| **Multiplexor** | `Ctrl + B` y luego `\|` / `-` | Divide la terminal en paneles verticales u horizontales. |
| **Multiplexor** | `Alt + Flechas` | Salto rápido directo entre paneles sin pulsar prefijo. |
| **Multiplexor** | `Ctrl + B` y luego `d` | Desacopla la sesión dejándola viva en segundo plano. |
| **Multiplexor** | `tmux attach -t <nom>` | Reconecta a una sesión existente (`tmux ls` para listarlas). |
| **Multiplexor** | `Ctrl + B` y luego `c` | Crea una nueva ventana/pestaña limpia dentro de tmux. |
| **Búsqueda FZF** | `Ctrl + R` | Menú interactivo difuso de historial de comandos. |
| **Búsqueda FZF** | `Ctrl + T` | Buscador de archivos con previsualización en vivo en `batcat`. |
| **Búsqueda FZF** | `Alt + C` | Buscador de carpetas con previsualización en árbol en `eza`. |
| **Búsqueda FZF** | `**<Tab>` | Autocompletado difuso en rutas, comandos y variables. |
| **Archivos** | `ls`, `ll`, `tree` | Listado con iconos, colores por extensión y estado Git (`eza`). |
| **Archivos** | `cat <archivo>` | Visor paginado con colores de sintaxis (`batcat`). |
| **Archivos** | `nano <archivo>` | Editor interactivo con ratón y tema Cyberpunk (`micro`). |
| **Archivos** | `md <doc.md>` | Lector formateado de archivos Markdown (`glow`). |
| **Navegación** | `z <carpeta>` | Salto inteligente a cualquier directorio (`zoxide`). |
| **Navegación** | `..`, `...`, `....` | Retroceso rápido de 1, 2 o 3 niveles de carpetas. |
| **Navegación** | `mkcd <carpeta>` | Crea la carpeta y entra en ella inmediatamente. |
| **Navegación** | `cdw`, `cdd`, `cdp` | Atajos directos a Windows: usuario (`cdw`), descargas (`cdd`) y GitHub (`cdp`). |
| **Productividad** | `opgx` | Lanza el navegador Opera GX directamente desde la consola. |
| **Git** | `lg` | Panel visual TUI interactivo para Git (`lazygit`). |
| **Git** | `gst`, `gdiff`, `glog` | Estado corto, diffs coloreados con delta y árbol de historial. |
| **Docker** | `lzd` | Panel interactivo TUI para contenedores (`lazydocker`). |
| **Productividad** | `app <nombre>` | Lanzador universal de programas de Windows desde la terminal. |
| **Productividad** | `open <ruta/url>` | Abre archivos, carpetas o webs en Windows. |
| **Productividad** | `copy` / `pbcopy` | Copia la salida de un comando al portapapeles de Windows (`clip.exe`). |
| **Productividad** | `cheat <cmd>` / `tldr` | Chuleta interactiva limpia con ejemplos y fallback offline. |
| **Productividad** | `fkill` | Selector difuso para cerrar procesos. |
| **Productividad** | `extract <arch>` | Descompresor universal multi-formato (incluye `.7z` y `.tar.gz`). |
| **Colores Sistema**| `ping`, `make`, `ps` | Coloreador sintáctico automático mediante `grc`. |
| **Telemetría** | `weather [ciudad]` | Widget meteorológico con paleta Cyberpunk. |
| **Telemetría** | `ports` | Muestra puertos TCP/UDP a la escucha en el sistema. |
| **Telemetría** | `clean-ram` | Libera la caché de WSL y se la devuelve a Windows. |
| **Ambiente** | `matrix`, `netrunner` | Lluvia digital Cyberpunk continua a velocidad moderada `-u 7`. |
| **Ambiente** | `clock` | Reloj digital gigante en paleta de la terminal. |

---
> [!TIP]
> Todo este ecosistema se encuentra definido, versionado y centralizado en los instaladores:
> * Maestro Pro: [setup_terminal_V3.py](./setup_terminal_V3.py)
> * Edición Aesthetic: [setup_terminal_v3_1.py](./setup_terminal_v3_1.py)
> * Servidores Cloud: [setup_terminal_gcloud.py](./setup_terminal_gcloud.py)

---

## 19. Instalación Segura: Copias de Seguridad y Reinstalación

Los instaladores Cyberpunk (`setup_terminal_v3_1.py`, `V3` y `terminal_turbo.py`) son seguros de ejecutar varias veces:

* **Copias de seguridad**: antes de sobrescribir archivos se guarda una copia en `~/.terminal_setup_backups/<fecha>/`. El `settings.json` de Windows Terminal y el `.wslconfig` se copian junto al original como `.bak_pre_cyberpunk`.
* **`.bashrc` sin duplicados**: el bloque propio termina con `# --- END CYBERPUNK CONFIG ---`; al reinstalar se reemplaza solo ese bloque y se conserva lo que hayas añadido tú.
* **Git**: la configuración se escribe en `~/.gitconfig.cyberpunk` y se enlaza con `include.path`, sin tocar tu `.gitconfig` personal.
* **`.wslconfig`**: respeta los valores que ya tengas (incluida la codificación UTF-16) y añade solo lo necesario.
* **Paquetes `apt`**: si falla uno, se instalan los demás uno a uno en lugar de abortar.
