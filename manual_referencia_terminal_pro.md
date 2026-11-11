
# Manual de Referencia de la Terminal: AlexTec // Studio Pro (Clay Slate)

Bienvenido a la documentación oficial del entorno **AlexTec // Studio Pro**. Este documento recopila la arquitectura, paleta cromática, configuración del editor Vim para Python, mapa de colores de archivos y comandos avanzados del perfil Pro.

> La edición ligera para servidores en la nube (`setup_terminal_pro_gcloud.py`) comparte esta misma paleta **Clay Slate**, sin `ble.sh` ni extras de escritorio, para que las conexiones SSH sigan siendo instantáneas.

---

## 1. Filosofía de Diseño: Rendimiento, Cero Fatiga y Distinción Semántica

A diferencia de las configuraciones recreativas saturadas o monocromáticas, **Studio Pro (Clay Slate)** está diseñado según estándares de ingeniería de software:
1. **Contraste Semántico Calibrado**: Ningún elemento comparte el mismo tono cromático. Cada token (funciones, clases, palabras clave, cadenas, números, built-ins) tiene una identidad visual unívoca, sobre un fondo cálido que cansa menos la vista.
2. **Latencia Cero en ThinkPad**: Se eliminan comprobaciones I/O síncronas hacia el sistema de archivos NTFS de Windows en cada pulsación del teclado (`ble.sh` optimizado).
3. **Inmunización contra permisos `777` en `/mnt`**: Los discos de Windows montados en WSL2 asignan permisos de ejecución a todos los archivos. El mapa de colores de `eza` anula ese falso positivo y colorea cada archivo según su formato real.
4. **Resiliencia en Scripts**: Todos los alias y funciones son compatibles con tuberías Unix (`|`), scripts no interactivos y automatizaciones CI/CD.
5. **Instalación segura y reversible**: Antes de tocar nada se guarda una copia de tu configuración y el instalador se puede ejecutar varias veces sin duplicar nada (ver sección 8).

---

## 2. Paleta Cromática Maestra: Clay Slate

| Componente / Token | Color Hex | Función y Semántica Visual |
| :--- | :--- | :--- |
| **Fondo Base** | `#1F1E1D` | Slate cálido profundo (con 92% de acrílico, o sólido con `--solid`) |
| **Texto Base / Foreground** | `#F0EEE6` | Crema de alto contraste sin destellos |
| **Azul Cielo (Sky)** | `#6A9BCB` | Funciones, métodos, directorios y `python` en el prompt |
| **Arcilla (Clay)** | `#D97757` | Color de marca: cápsula del prompt, cursor, palabras clave (`def`, `class`, `if`, `return`), Markdown y PDF |
| **Verde Cactus** | `#8BA370` | Strings, cadenas de texto, ramas Git y scripts ejecutables |
| **Manila** | `#EBDBBC` | Clases, tipos, archivos `.py` y carpetas en el prompt |
| **Kraft** | `#D4A27F` | Números, booleanos, constantes, archivos de datos (`.json`, `.yaml`) y estado Git |
| **Niebla (Mist)** | `#BCD1CA` | Funciones built-in (`print`, `open`, `len`, `range`), operadores y enlaces simbólicos |
| **Rojo Coral** | `#C9585F` | `self`, `cls`, excepciones, códigos de error y archivos comprimidos |
| **Gris Pizarra** | `#87867F` | Comentarios en cursiva y metadatos secundarios |
| **Selección** | `#4A3B33` | Fondo del texto seleccionado |
| **Cursor de Terminal** | `#D97757` | Bloque arcilla de alta visibilidad |

El esquema se llama **Clay Slate** en Windows Terminal y sustituye al anterior al reinstalar.

---

## 3. Editor Vim: Entorno de Desarrollo Python Profesional

Vim 9.1 se aprovisiona con el esquema **Clay Slate TrueColor (24-bit)** y resaltado sintáctico Python nativo habilitado:

### Mejoras Activas en Vim (`~/.vimrc`)
* **TrueColor Activo (`set termguicolors`)**: Acceso al espacio de color completo de 16.7 millones de tonos.
* **Resaltado Total (`let python_highlight_all = 1`)**:
  * Funciones y llamadas a métodos en azul cielo (`#6a9bcb`).
  * Clases y tipos en manila (`#ebdbbc`) y decoradores en kraft (`#d4a27f`).
  * Built-ins (`print`, `open`, `range`, `len`, `dict`, `list`) en niebla (`#bcd1ca`).
  * `self` y excepciones en rojo coral (`#c9585f`).
  * Cadenas de texto y docstrings en verde cactus y gris cursiva.
* **Navegación e Indentación**:
  * Numeración híbrida (línea actual absoluta, demás relativas para saltos con `5j`, `10k`).
  * Indentación estándar PEP 8 (4 espacios automáticos, sin tabs duros).
  * Resaltado de línea del cursor (`set cursorline`).
  * Búsqueda incremental (`incsearch`) con limpieza del resaltado pulsando <kbd>Ctrl</kbd> + <kbd>L</kbd>.

> **Cambio respecto a versiones anteriores:** el resaltado de búsqueda ya no se limpia con <kbd>Esc</kbd>. Mapear <kbd>Esc</kbd> en Vim dentro de una terminal rompía las flechas y otras secuencias de teclas. Usa <kbd>Ctrl</kbd> + <kbd>L</kbd> (o `:noh`).

---

## 4. Mapa Cromático de Archivos (`ls` / `ll` / `eza`)

Cada archivo en `/mnt/c` y `/mnt/e` tiene su propio color e icono, en lugar de verse todo verde:

| Tipo de Archivo | Extensiones | Color Visual | Icono Nerd Font |
| :--- | :--- | :--- | :---: |
| **Código Python** | `.py`, `.ipynb` | Manila (`#ebdbbc`) | `` |
| **Documentación / Notas** | `.md`, `.pdf` (`#d97757`), `.txt` (`#f0eee6`) | Arcilla (`#d97757`) / Crema | `` / `󰂺` |
| **Datos y Configuración** | `.json`, `.yaml`, `.yml`, `.toml` | Kraft (`#d4a27f`) | `` / `` |
| **Web / TypeScript** | `.js`, `.ts`, `.jsx`, `.tsx` | Kraft / Azul Cielo | `` / `` |
| **Scripts Shell** | `.sh`, `.bash`, `.zsh` | Verde Cactus (`#8ba370`) | `` |
| **Comprimidos / Paquetes** | `.zip`, `.tar`, `.gz`, `.7z`, `.rar` | Rojo Coral (`#c9585f`) | `` |
| **Multimedia e Imágenes** | `.png`, `.jpg`, `.svg`, `.mp4` | Arcilla (`#d97757`) | `󰋩` / `󰕧` |
| **Carpetas / Directorios** | Directorios de sistema y proyecto | Azul Cielo en negrita (`#6a9bcb`) | `` |

---

## 5. Tabla Maestra de Comandos y Herramientas

| Comando Clásico | Comando Pro | Descripción y Ventajas |
| :--- | :--- | :--- |
| `cat archivo` | `cat archivo` *(alias `batcat`)* | Resaltado sintáctico con el tema `ansi` (sigue la paleta del terminal), números de línea e integración Git. Seguro en tuberías. |
| `ls` | `ls` *(alias `eza`)* | Agrupa directorios primero, iconos obligatorios (`--icons=always`) y colores por extensión. |
| `ls -la` | `ll` | Listado detallado profesional con metadatos de Git por archivo. |
| `tree` | `tree` o `lt` | Árbol visual con iconos e indentación limpia. |
| `grep texto` | `rg texto` | **Ripgrep**: Búsqueda recursiva multihilo a velocidad C/Rust respetando `.gitignore`. |
| `find . -name` | `fd patrón` | **Fd-find**: Búsqueda de archivos simplificada y coloreada. |
| `cd carpeta` | `z carpeta` | **Zoxide**: Salto inteligente por frecuencia y recencia (`frecency`) sin mensajes falsos. |
| `git status` | `gst` / `lg` | `gst` para vista compacta; `lg` para abrir la TUI interactiva de **LazyGit**. |
| `nano` | `micro` | Editor de consola moderno con ratón, pestañas y atajos universales (`Ctrl+S`, `Ctrl+Q`). |
| `vim` | `vim` | Editor profesional con Clay Slate, TrueColor y resaltado Python completo. |
| `cat README.md` | `md README.md` | **Glow**: visor de Markdown renderizado en el terminal (alias de `glow -p`). Se instala automáticamente. |

### Atajos de navegación hacia Windows

| Comando | Acción |
| :--- | :--- |
| `cdw` | Carpeta personal de Windows (`C:\Users\<tu usuario>`). El usuario se detecta solo, no está fijado en el script. |
| `cdd` | Carpeta de Descargas de Windows. |
| `cdp` | Repositorios en `Documents/GitHub`. |
| `cdev` / `cdw_ext4` | Espacio de trabajo nativo en Linux (`~/dev`), mucho más rápido para compilar. |
| `mnt` | Raíz de los discos de Windows (`/mnt`). |
| `opgx` | Abre Opera GX desde la terminal. |

### Portapapeles y apertura de archivos

| Comando | Acción |
| :--- | :--- |
| `comando \| copy` | Copia la salida al portapapeles de Windows (`cat ~/.ssh/id_rsa.pub \| copy`). Respeta tildes y `ñ`. |
| `copy archivo.txt` | Copia el contenido de un archivo. `pbcopy` es un alias equivalente. |
| `paste` | Escribe el contenido del portapapeles en la salida (`paste > nota.txt`). Alias: `pbpaste`. |
| `cpwd` | Copia al portapapeles la ruta de la carpeta actual. |
| `open [ruta]` | Abre una carpeta en el Explorador de Windows o un archivo con su programa predeterminado. Sin argumento abre la carpeta actual. |

---

## 6. Atajos FZF Inteligentes

* <kbd>Ctrl</kbd> + <kbd>T</kbd> : Busca cualquier archivo en el directorio actual con **previsualización de código en vivo a la derecha** (`batcat`).
* <kbd>Alt</kbd> + <kbd>C</kbd> : Busca y salta interactivamente a cualquier subcarpeta con **árbol visual en vivo** (`eza`).
* <kbd>Ctrl</kbd> + <kbd>R</kbd> : Búsqueda interactiva en el historial de comandos de Bash.

---

## 7. Clima, Reloj y Matrix

Utilidades de ambiente con los colores de la paleta. Los paquetes `tty-clock` y `cmatrix` se instalan automáticamente.

| Comando | Descripción |
| :--- | :--- |
| `weather [ciudad]` | Pronóstico del tiempo (ej.: `weather Madrid`) con la paleta Clay Slate. Si no hay conexión avisa y devuelve un error en lugar de quedarse en blanco. |
| `clock` / `clock-fig` / `clock-sky` | Reloj digital gigante en kraft / fig / azul cielo. |
| `matrix` / `matrix-fig` / `matrix-sky` | Lluvia digital en kraft / fig / azul cielo (`-u 7`). |

* **Ancho mínimo para `weather`:** con **126 columnas o más** se muestran las 4 franjas del día (mañana, mediodía, tarde y noche). Por debajo cambia al formato estrecho con 2 franjas, y con menos de 65 columnas solo muestra el tiempo actual. El instalador abre las ventanas nuevas de Windows Terminal con **126 columnas × 30 filas**.
* `tty-clock` y `cmatrix` solo aceptan los 8 colores ANSI básicos, así que no pueden reproducir el arcilla exacto: usan el tono más cercano de la paleta.

---

## 8. Instalación, Mantenimiento y Recuperación

### Instalar o actualizar

```powershell
python setup_terminal_pro.py              # Windows: Windows Terminal + WSL
python setup_terminal_pro.py --solid      # Igual, con fondo sólido (sin acrílico)
python3 setup_terminal_pro.py --wsl       # Dentro de WSL / Linux nativo
python3 setup_terminal_pro.py --dry-run   # Simulación: muestra qué haría sin modificar nada
```

* Se puede ejecutar todas las veces que haga falta: el bloque del `.bashrc` se reemplaza (no se duplica) y todo lo que añadas tú **después** del bloque se conserva.
* Si faltan herramientas (`eza`, `starship`, `fastfetch`, `glow`, `ble.sh`, `tty-clock`, `cmatrix`…), el instalador las instala. Desde Windows lo hace como root dentro de WSL, sin pedir contraseña.
* La distro de WSL (Ubuntu, Ubuntu-24.04…) y la ruta del script se detectan automáticamente.

### Copias de seguridad y reversión

Antes de modificar nada se guarda una copia en `~/.terminal_pro_backups/<fecha>/` (`.bashrc`, `.blerc`, `starship.toml`, `fastfetch`, `.vimrc`, tema de Vim y de `eza`) y, en Windows, también el `settings.json` de Windows Terminal.

```powershell
python setup_terminal_pro.py --rollback           # Vuelve al estado anterior a la última instalación
python setup_terminal_pro.py --rollback-original  # Vuelve al estado anterior a la PRIMERA instalación
```

Desde Windows, ambos comandos revierten también la configuración de dentro de WSL. `--rollback-original` elimina los archivos que no existían antes de instalar.

### Utilidades de mantenimiento

* **Limpieza de RAM en WSL**: ejecuta `clean-ram` para purgar cachés del kernel Linux y sincronizar discos.
* **Cierre forzado de procesos**: ejecuta `fkill` para abrir un menú FZF y matar procesos bloqueados.
* **Bienvenida (`fastfetch`)**: se muestra una sola vez por sesión, incluso si el `.bashrc` se carga más de una vez.
