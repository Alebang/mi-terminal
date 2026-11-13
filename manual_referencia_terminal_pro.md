
# Manual de Referencia de la Terminal: AlexTec // Studio Pro (Clay Slate) — V5.0

Bienvenido a la documentación oficial del entorno **AlexTec // Studio Pro**. Este documento recopila:
- la arquitectura y la paleta de la interfaz;
- los colores del código;
- el editor Vim;
- el mapa de colores de archivos;
- los comandos;
- los ajustes de rendimiento de WSL;
- la instalación con `setup_terminal_pro.py`.

> La edición ligera para servidores en la nube (`setup_terminal_pro_gcloud.py`) comparte la paleta **Clay Slate**, sin `ble.sh` ni extras de escritorio, para que las conexiones SSH sigan siendo instantáneas.

---

## 1. Filosofía de Diseño

1. **Dos capas de color**:
   - la **interfaz** (Windows Terminal, prompt, `ls`, menús, barras) usa la paleta cálida **Clay Slate**;
   - el **código** (`cat`, `git diff`, Vim, micro…) usa los **colores con los que Claude muestra el código**, con unos ajustes para que no haya tanto blanco.
2. **Color verdadero (24 bits) en todas partes**: Windows Terminal no define `COLORTERM`, así que el `.bashrc` lo define (`COLORTERM=truecolor`). Sin él, delta, lazygit, glow o micro aproximan los colores a 256 tonos.
3. **Latencia cero**:
   - Windows no está en el PATH de Linux, y buscar un comando que no existe pasa de ~600 ms a ~50 ms.
   - `ble.sh` está optimizado y los servicios innecesarios de systemd están desactivados.
4. **Inmunización contra permisos `777` en `/mnt`**: el mapa de colores de `eza` anula ese falso positivo y colorea cada archivo según su formato real.
5. **Resiliencia en scripts**: alias y funciones compatibles con tuberías (`ls | xargs` ya no arrastra iconos) y con scripts no interactivos.
6. **Instalación segura y reversible**: se guarda una copia antes de tocar nada, y se puede ejecutar varias veces sin duplicar nada (ver sección 10).

---

## 2. Paleta de la Interfaz: Clay Slate

Esquema **Clay Slate** de Windows Terminal (perfil `Ubuntu`):

| Componente / Token | Color Hex | Uso |
| :--- | :--- | :--- |
| **Fondo** | `#1F1E1D` | Slate cálido profundo. Perfil **opaco** por defecto (translúcido con `--acrylic`). |
| **Texto** | `#F0EEE6` | Crema de alto contraste. |
| **Superficie** | `#30302E` | Barras del prompt, tmux y lazygit, y selección de fzf. También es el color ANSI "negro": antes era igual que el fondo y ese texto no se veía. |
| **Arcilla (Clay)** | `#D97757` | Color de marca: cápsula del prompt, cursor, títulos, Markdown y PDF. |
| **Kraft** | `#D4A27F` | Estado de Git, archivos de datos y elementos activos. |
| **Manila** | `#EBDBBC` | Carpetas en el prompt y títulos de btop. |
| **Azul Cielo** | `#6A9BCB` / `#9DBFE0` | Directorios y ruta del prompt. |
| **Verde Cactus** | `#8BA370` / `#A3B87F` | Rama Git y scripts. |
| **Niebla** | `#BCD1CA` | Enlaces simbólicos e indicadores. |
| **Rojo Coral** | `#C9585F` / `#DE7367` | Errores y archivos comprimidos. |
| **Gris Pizarra** | `#87867F` | Metadatos, separadores y comentarios de la interfaz. |
| **Selección** | `#4A3B33` | Texto seleccionado. |
| **Cursor** | `#D97757` | Bloque arcilla. |

Además, el perfil `Ubuntu` usa `adjustIndistinguishableColors: indexed`. Con `always`, Windows Terminal "corregía" también los colores exactos del prompt y del código.

---

## 3. Colores del Código

Son los del tema **`claude-chat-dark`** de la app de Claude. Los marcados con ⚙️ son ajustes propios para reducir el blanco.

| Elemento | Color |
| :--- | :--- |
| Palabras clave (`def`, `class`, `if`, `return`, `import`, `self`) | **`#CC7BF4`** morado |
| Funciones y métodos, también las integradas (`len`, `print`) | **`#70B8FF`** azul |
| Textos entre comillas | **`#9BE963`** verde lima |
| Números, `True`, `False`, `None`, constantes, escapes | **`#5EEDED`** cian |
| ⚙️ Operadores (`=`, `+`, `*`, `+=`, `\|`, `&&`) | **`#5EEDED`** cian |
| Tipos y clases (`str`, `int`, `Caja`) | **`#FBAD60`** naranja |
| Parámetros | **`#F7AB5F`** naranja |
| Etiquetas HTML, claves JSON/JS/TOML y ⚙️ propiedades (`obj.prop`) | **`#F47B85`** rosa |
| Atributos HTML | **`#F0757F`** |
| ⚙️ Variables y texto normal del código | **`#E3D3B4`** arena |
| ⚙️ Puntuación (`( ) [ ] { } , : .`) | **`#9AA0AD`** gris tenue |
| Comentarios | **`#818898`** gris |

Sin negritas ni cursivas, como en Claude. El texto que no es código (párrafos de Markdown, páginas de `man`) sigue en `#EAECF0`.

**Dónde se aplica:**

| Herramienta | Cómo |
| :--- | :--- |
| `cat`, `man`, vista previa de fzf | Tema de bat `claude-code` (`BAT_THEME`). |
| `git diff`, lazygit | delta usa el mismo tema de bat. Los fondos de líneas añadidas y quitadas van en Clay Slate. |
| `micro` | Tema `clay-slate`: el código con estos colores y la interfaz (barra, números de línea) en Clay Slate. |
| `vim` | Tema `onedark.vim` (Clay Slate) con los grupos de código cambiados, más `~/.vim/after/syntax/python.vim`. |
| `md` (glow) | Bloques de código del tema `clay-slate.json`. |
| Lo que escribes (ble.sh) | Comandos en azul, `if`/`for` en morado, textos en verde, variables en naranja, `\|` y `&&` en cian. |
| `jq` | `JQ_COLORS`: claves en rosa, números en cian y textos en verde. |
| `python3` (consola) | `~/.config/python/startup.py` vía `PYTHONSTARTUP` (Python 3.14+). |

**Límites conocidos:**
- glow siempre pinta los bloques de código a 256 colores, así que salen aproximados.
- En Python, bat no distingue `item` de `.precio`, y las propiedades salen en arena; en JS/TS sí salen en rosa.
- Vim no marca las variables ni los parámetros de Python.

---

## 4. Editor Vim

Vim 9.1 con **TrueColor** (`set termguicolors`) y el tema `onedark.vim`, que, a pesar del nombre, es Clay Slate.

* **Interfaz en Clay Slate**: número de línea actual en manila, línea del cursor en `#30302E`, selección `#4A3B33` y barra de estado `#262624`.
* **Código con los colores de la sección 3**:
  * `True`, `False` y `None` como constantes;
  * los nombres de clase y los tipos integrados (`str`, `int`, `list`…) en naranja;
  * las funciones integradas (`len`, `print`) en azul.
* **Navegación e indentación**:
  * Numeración híbrida (absoluta en la línea actual y relativa en las demás, para saltos con `5j` o `10k`).
  * Indentación PEP 8 (4 espacios).
  * Línea del cursor resaltada.
  * Búsqueda incremental. El resaltado se limpia con <kbd>Ctrl</kbd> + <kbd>L</kbd> o `:noh`.

> Mapear <kbd>Esc</kbd> en Vim dentro de una terminal rompía las flechas, por eso el resaltado se limpia con <kbd>Ctrl</kbd> + <kbd>L</kbd>.

---

## 5. Mapa Cromático de Archivos (`ls` / `ll` / `eza`)

| Tipo de Archivo | Extensiones | Color | Icono Nerd Font |
| :--- | :--- | :--- | :---: |
| **Código Python** | `.py`, `.ipynb` | Manila (`#ebdbbc`) | `` |
| **Documentación / Notas** | `.md`, `.pdf` (`#d97757`), `.txt` (`#f0eee6`) | Arcilla / Crema | `` / `󰂺` |
| **Datos y Configuración** | `.json`, `.yaml`, `.yml`, `.toml` | Kraft (`#d4a27f`) | `` / `` |
| **Web / TypeScript** | `.js`, `.ts`, `.jsx`, `.tsx` | Kraft / Azul Cielo | `` / `` |
| **Scripts Shell** | `.sh`, `.bash`, `.zsh` | Verde Cactus (`#8ba370`) | `` |
| **Comprimidos** | `.zip`, `.tar`, `.gz`, `.7z`, `.rar` | Rojo Coral (`#c9585f`) | `` |
| **Multimedia** | `.png`, `.jpg`, `.svg`, `.mp4` | Arcilla (`#d97757`) | `󰋩` / `󰕧` |
| **Carpetas** | Directorios | Azul Cielo en negrita (`#6a9bcb`) | `` |

Los iconos se muestran en pantalla, pero **no** en tuberías (`--icons=auto`): `ls | cat` o `ls | xargs` reciben solo los nombres.

---

## 6. Tabla Maestra de Comandos y Herramientas

| Comando Clásico | Comando Pro | Descripción |
| :--- | :--- | :--- |
| `cat archivo` | `cat archivo` *(alias `batcat`)* | Resaltado con los colores de código de Claude (tema `claude-code`). Seguro en tuberías. |
| `ls` | `ls` *(alias `eza`)* | Directorios primero, iconos (solo en pantalla) y colores por extensión. |
| `ls -la` | `ll` | Listado detallado con el estado de Git por archivo. |
| `tree` | `tree` o `lt` | Árbol visual con iconos. |
| `grep texto` | `rg texto` | **Ripgrep**: búsqueda recursiva multihilo que respeta `.gitignore`. |
| `find . -name` | `fd patrón` | **Fd-find**: búsqueda de archivos simplificada. |
| `cd carpeta` | `z carpeta` | **Zoxide**: salto inteligente por frecuencia y recencia. |
| `git status` | `gst` / `lg` | `gst` para la vista compacta; `lg` abre **LazyGit**. |
| `git diff` | `git diff` | Pasa por **delta**: lado a lado, números de línea y colores de código. |
| `nano` | `micro` | Editor con ratón y atajos universales (`Ctrl+S`, `Ctrl+Q`). Es el `EDITOR` por defecto. |
| `vim` | `vim` | Editor profesional con TrueColor (sección 4). |
| `cat README.md` | `md README.md` | **Glow**: Markdown renderizado (alias de `glow -p`). |
| `man comando` | `man comando` | Pasa por bat y sale limpio, sin restos `1m`/`0m` (`MANROFFOPT=-c`, por groff 1.23). |
| — | `jq`, `python3` | JSON y consola de Python con los colores de código. |
| — | `lzd` | **LazyDocker**: panel de contenedores. |

### Atajos de navegación hacia Windows

| Comando | Acción |
| :--- | :--- |
| `cdw` | Carpeta personal de Windows (`C:\Users\<tu usuario>`). Si el usuario de Linux y el de Windows coinciden, es instantáneo. |
| `cdd` | Carpeta de Descargas de Windows. |
| `cdp` | Repositorios en `Documents/GitHub`. |
| `cdev` | Espacio de trabajo nativo en Linux (`~/dev`), mucho más rápido para repositorios con mucho git, npm o compilación. |
| `mnt` | Raíz de los discos de Windows (`/mnt`). La terminal arranca aquí. |
| `opgx` | Abre Opera GX desde la terminal. |

### Portapapeles, navegador y programas de Windows

| Comando | Acción |
| :--- | :--- |
| `comando \| copy` | Copia la salida al portapapeles de Windows. Respeta tildes y `ñ`. `pbcopy` es equivalente. |
| `copy archivo.txt` | Copia el contenido de un archivo. |
| `pbpaste` | Escribe el contenido del portapapeles (`pbpaste > nota.txt`). No se llama `paste` para no tapar el `paste` de Linux, que une archivos por columnas (`paste a.txt b.txt`). |
| `cpwd` | Copia la ruta de la carpeta actual. |
| `open [ruta]` | Abre una carpeta en el Explorador o un archivo con su programa predeterminado. |
| `xdg-open <URL o archivo>` | Abre URLs y archivos con el programa predeterminado de Windows. Es también el `BROWSER` (por ejemplo, el inicio de sesión de `gh`). |
| `code .` | Abre VS Code en la carpeta actual. |
| Copiar y pegar en la Terminal | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>C</kbd> y <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>V</kbd>. <kbd>Ctrl</kbd>+<kbd>C</kbd> vuelve a interrumpir procesos. |

> Windows ya no está en el PATH de Linux. Los programas de Windows que se usan están enlazados en `~/.local/winbin` (`cmd.exe`, `clip.exe`, `explorer.exe`, `notepad.exe`, `wsl.exe`, `powershell.exe`, `pwsh.exe` si existe y `code`). Para usar otro desde WSL, añade un enlace allí: `ln -s "/mnt/c/ruta/programa.exe" ~/.local/winbin/`.

---

## 7. Atajos FZF

* <kbd>Ctrl</kbd> + <kbd>T</kbd>: busca archivos con **previsualización del código** a la derecha.
* <kbd>Alt</kbd> + <kbd>C</kbd>: salta a cualquier subcarpeta con **árbol en vivo** (`eza`).
* <kbd>Ctrl</kbd> + <kbd>R</kbd>: búsqueda en el historial; la coincidencia sale con fondo kraft.

---

## 8. Clima, Reloj, Matrix, tmux y btop

| Comando | Descripción |
| :--- | :--- |
| `weather [ciudad]` | Pronóstico del tiempo con la paleta Clay Slate. Si no hay conexión, avisa. |
| `clock` / `clock-fig` / `clock-sky` | Reloj digital gigante en kraft / fig / azul cielo. |
| `matrix` / `matrix-fig` / `matrix-sky` | Lluvia digital en kraft / fig / azul cielo. |
| `tmux` | Barra en Clay Slate: "ALEXTEC" en arcilla, sesión y ventana activa en kraft, reloj en azul cielo y borde del panel activo en kraft. |
| `btop` | Monitor del sistema con el tema `clay-slate`. |

* **Ancho para `weather`:** con 126 columnas o más se ven las 4 franjas del día. La Terminal abre las ventanas con 126 × 30.
* `tty-clock` y `cmatrix` solo aceptan los 8 colores ANSI básicos, así que usan el tono más cercano de la paleta.

---

## 9. Rendimiento y Comportamiento de WSL

| Ajuste | Dónde | Efecto |
| :--- | :--- | :--- |
| `networkingMode=mirrored` | `C:\Users\<usuario>\.wslconfig` | WSL tiene la misma IP que Windows y `localhost` funciona en ambos sentidos. Funciona mejor con VPN. Cuesta ~1,7 s más en el arranque en frío. |
| `dnsTunneling=true`, `autoProxy=true` | `.wslconfig` | El DNS se resuelve a través de Windows, lo que es más estable al cambiar de red. |
| `vmIdleTimeout=600000` | `.wslconfig` | La VM sigue viva 10 min tras cerrar la última pestaña: no hay arranque en frío al volver. |
| `autoMemoryReclaim=gradual` | `.wslconfig` | WSL devuelve a Windows la memoria que no usa, poco a poco y sin vaciar la caché de golpe. |
| `memory`, `swap` | `.wslconfig` | **El instalador no los toca**: dependen de cada equipo. Son un máximo, no una reserva. |
| `appendWindowsPath = false` | `/etc/wsl.conf` | Las rutas de Windows no entran en el PATH. Buscar un comando que no existe pasa de ~600 ms a ~50 ms. |
| Servicios | systemd | Desactivados `snapd`, `landscape-client` y `wsl-pro`. **Docker arranca solo al primer uso** (`docker.socket`). El arranque de systemd baja de ~1,7 s a ~0,5 s. |

Los cambios de `.wslconfig` y `wsl.conf` se aplican tras cerrar las pestañas de Ubuntu y ejecutar `wsl --shutdown` en PowerShell.

> Desde otros equipos de la red **no** se llega a WSL: el firewall de Hyper-V bloquea por defecto las conexiones entrantes. Desde PowerShell, usa `127.0.0.1` en lugar de `localhost` con `Invoke-WebRequest`.

---

## 10. Instalación, Mantenimiento y Recuperación

### Instalar o actualizar

```powershell
python setup_terminal_pro.py              # Windows: Windows Terminal + .wslconfig + WSL
python setup_terminal_pro.py --acrylic    # Igual, con el perfil Ubuntu translucido
python setup_terminal_pro.py --dry-run    # Simulacion: muestra que haria sin modificar nada
python3 setup_terminal_pro.py --wsl       # Dentro de WSL / Linux nativo
```

* **Desde Windows** el instalador:
  1. configura Windows Terminal y `.wslconfig`;
  2. dentro de WSL, instala los paquetes y configura `wsl.conf` y los servicios como root, sin pedir contraseña;
  3. por último, despliega tu configuración de usuario.
* Instala lo que falte: `eza`, `starship`, `fastfetch`, `glow`, `lazygit`, `git-delta`, `tmux`, `jq`, `gh`, `ble.sh`, `tty-clock`, `cmatrix`…
* Se puede ejecutar varias veces. El bloque del `.bashrc` se reemplaza sin duplicarse, y lo que añadas **después** del marcador `# --- END STUDIO PRO CONFIG ---` se conserva.
* La distro de WSL y tu usuario de Windows se detectan solos.
* `--solid` se sigue aceptando, pero ya no hace falta: el perfil es opaco por defecto.

Después de instalar:
1. Cierra las pestañas de Ubuntu y ejecuta `wsl --shutdown` para aplicar `.wslconfig` y `wsl.conf`.
2. Abre una pestaña nueva y comprueba que `echo $COLORTERM` devuelve `truecolor`.

### Copias de seguridad y reversión

Antes de modificar nada se guarda una copia en `~/.terminal_pro_backups/<fecha>/`:
- **En WSL:** `.bashrc`, `.blerc`, `.gitconfig`, `.tmux.conf`, `.vimrc` y los temas de Vim, starship, eza, fastfetch, micro, lazygit, glow, bat, btop y Python.
- **En Windows:** el `settings.json` de Windows Terminal y `.wslconfig`.
- `/etc/wsl.conf` se copia junto a sí mismo como `wsl.conf.bak-<fecha>`.

```powershell
python setup_terminal_pro.py --rollback           # Vuelve al estado anterior a la ultima instalacion
python setup_terminal_pro.py --rollback-original  # Vuelve al estado anterior a la PRIMERA instalacion
```

Desde Windows, ambos comandos revierten también la configuración de dentro de WSL. `--rollback-original` elimina los archivos que no existían antes de instalar.

### Utilidades de mantenimiento

* **Cierre forzado de procesos**: `fkill` abre un menú FZF para matar procesos bloqueados.
* **Bienvenida (`fastfetch`)**: se muestra una vez por sesión. Solo enseña el disco de Linux, `C:` y `E:` (si existe); el disco de solo lectura con las cabeceras del kernel que monta WSL 3 se oculta.
* **Memoria de WSL**: ya no hace falta `clean-ram`. `autoMemoryReclaim=gradual` devuelve la memoria a Windows automáticamente.

### Si algo no se ve bien

| Síntoma | Causa y solución |
| :--- | :--- |
| Colores apagados o "de 256 colores" en delta, lazygit o micro | `echo $COLORTERM` debe decir `truecolor`. Abre una pestaña nueva de Windows Terminal. |
| `man` con restos `1mNAME0m` | Falta `MANROFFOPT=-c` (lo pone el bloque del `.bashrc`). |
| `code` o `clip.exe` no funcionan en un script | Los scripts no interactivos no cargan el `.bashrc` y no ven `~/.local/winbin`. Usa la ruta completa o `bash -i`. |
| Bytes raros al usar `ls` en tuberías | Alias antiguo con `--icons=always`. Reinstala o usa `--icons=auto`. |
