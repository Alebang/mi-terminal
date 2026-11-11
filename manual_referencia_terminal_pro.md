# Manual de Referencia de la Terminal: AlexTec // Studio Pro (One Dark Pro Vivid)

Bienvenido a la documentación oficial del entorno **AlexTec // Studio Pro**. Este documento recopila la arquitectura, paleta cromática, configuración del editor Vim para Python, mapa de colores de archivos y comandos avanzados del nuevo perfil predeterminado.

---

## 1. Filosofía de Diseño: Rendimiento, Cero Fatiga y Distinción Semántica

A diferencia de las configuraciones recreativas saturadas o monocromáticas, **Studio Pro (One Dark Pro Vivid)** está diseñado según estándares de ingeniería de software:
1. **Contraste Semántico Calibrado**: Ningún elemento comparte el mismo tono cromático. Cada token (funciones, clases, palabras clave, cadenas, números, built-ins) tiene una identidad visual unívoca.
2. **Latencia Cero en ThinkPad**: Se eliminan comprobaciones I/O síncronas hacia el sistema de archivos NTFS de Windows en cada pulsación del teclado (`ble.sh` optimizado).
3. **Inmunización contra permisos `777` en `/mnt`**: Los discos de Windows montados en WSL2 asignan permisos de ejecución a todos los archivos. El nuevo mapa `EZA_COLORS` y `LS_COLORS` anula ese falso positivo y colorea cada archivo según su formato real.
4. **Resiliencia en Scripts**: Todos los alias y funciones son compatibles con tuberías Unix (`|`), scripts no interactivos y automatizaciones CI/CD.

---

## 2. Paleta Cromática Maestra: One Dark Pro (Vivid)

| Componente / Token | Color Hex | Función y Semántica Visual |
| :--- | :--- | :--- |
| **Fondo Base** | `#1E222A` | Carbón obsidiana profundo con 92% de acrílico |
| **Texto Base / Foreground** | `#ABB2BF` | Blanco plata de alto contraste sin destellos |
| **Azul Zafiro** | `#61AFEF` | Funciones, métodos, rutas de directorios y host |
| **Violeta Eléctrico** | `#C678DD` | Palabras clave (`def`, `class`, `if`, `return`), entornos de lenguaje |
| **Verde Esmeralda** | `#98C379` | Strings, cadenas de texto, ramas Git limpias y scripts ejecutables |
| **Amarillo Dorado** | `#E5C07B` | Clases, tipos, archivos `.py` y estado Git pendiente |
| **Naranja Melocotón** | `#D19A66` | Números, booleanos, constantes, archivos de datos (`.json`, `.yaml`) |
| **Cian Turquesa** | `#56B6C2` | Funciones built-in (`print`, `open`, `len`, `range`), operadores y fzf |
| **Rojo Coral Rubí** | `#E06C75` | `self`, `cls`, excepciones, códigos de error y archivos comprimidos |
| **Gris Pizarra** | `#5C6370` | Comentarios en cursiva y metadatos secundarios |
| **Cursor de Terminal** | `#528BFF` | Bloque azul zafiro luminoso de alta visibilidad |

---

## 3. Editor Vim: Entorno de Desarrollo Python Profesional

Vim 9.1 ha sido completamente aprovisionado con el esquema **One Dark Pro TrueColor (24-bit)** y resaltado sintáctico Python nativo habilitado:

### Mejoras Activas en Vim (`~/.vimrc`)
* **TrueColor Activo (`set termguicolors`)**: Acceso al espacio de color completo de 16.7 millones de tonos.
* **Resaltado Total (`let python_highlight_all = 1`)**:
  * Funciones y llamadas a métodos en azul zafiro (`#61afef`).
  * Clases y decoradores en dorado (`#e5c07b` y `#d19a66`).
  * Built-ins (`print`, `open`, `range`, `len`, `dict`, `list`) en cian turquesa (`#56b6c2`).
  * `self` y excepciones en rojo coral (`#e06c75`).
  * Cadenas de texto y docstrings en verde esmeralda y gris cursiva.
* **Navegación e Indentación**:
  * Numeración híbrida (línea actual absoluta, demás relativas para saltos con `5j`, `10k`).
  * Indentación estándar PEP 8 (4 espacios automáticos, sin tabs duros).
  * Resaltado de línea del cursor (`set cursorline`).
  * Búsqueda incremental (`incsearch`) con limpieza automática pulsando <kbd>ESC</kbd>.

---

## 4. Mapa Cromático de Archivos (`ls` / `ll` / `eza`)

Se ha corregido el problema por el cual todos los archivos en `/mnt/c` y `/mnt/e` se veían verdes. Ahora cada archivo tiene su propio color e icono:

| Tipo de Archivo | Extensiones | Color Visual | Icono Nerd Font |
| :--- | :--- | :--- | :---: |
| **Código Python** | `.py`, `.ipynb` | Amarillo Dorado (`#e5c07b`) | `` |
| **Documentación / Notas** | `.md`, `.pdf` (`#c678dd`), `.txt` (`#abb2bf`) | Violeta Eléctrico (`#c678dd`) / Plata | `` / `󰂺` |
| **Datos y Configuración** | `.json`, `.yaml`, `.yml`, `.toml` | Naranja Melocotón (`#d19a66`) | `` / `` |
| **Web / TypeScript** | `.js`, `.ts`, `.jsx`, `.tsx` | Naranja / Azul Cielo | `` / `` |
| **Scripts Shell** | `.sh`, `.bash`, `.zsh` | Verde Lima (`#98c379`) | `` |
| **Comprimidos / Paquetes** | `.zip`, `.tar`, `.gz`, `.7z`, `.rar` | Rojo Coral (`#e06c75`) | `` |
| **Multimedia e Imágenes** | `.png`, `.jpg`, `.svg`, `.mp4` | Violeta Eléctrico (`#c678dd`) | `󰋩` / `󰕧` |
| **Carpetas / Directorios** | Directorios de sistema y proyecto | Azul Zafiro en negrita (`#61afef`) | `` |

---

## 5. Tabla Maestra de Comandos y Herramientas

| Comando Clásico | Comando Pro | Descripción y Ventajas |
| :--- | :--- | :--- |
| `cat archivo` | `cat archivo` *(alias `batcat`)* | Resaltado sintáctico TrueColor, números de línea e integración Git. Seguro en tuberías. |
| `ls` | `ls` *(alias `eza`)* | Agrupa directorios primero, iconos obligatorios (`--icons=always`) y colores por extensión. |
| `ls -la` | `ll` | Listado detallado profesional con metadatos de Git por archivo. |
| `tree` | `tree` o `lt` | Árbol visual con iconos e indentación limpia. |
| `grep texto` | `rg texto` | **Ripgrep**: Búsqueda recursiva multihilo a velocidad C/Rust respetando `.gitignore`. |
| `find . -name` | `fd patrón` | **Fd-find**: Búsqueda de archivos simplificada y coloreada. |
| `cd carpeta` | `z carpeta` | **Zoxide**: Salto inteligente por frecuencia y recencia (`frecency`) sin mensajes falsos. |
| `git status` | `gst` / `lg` | `gst` para vista compacta; `lg` para abrir la TUI interactiva de **LazyGit**. |
| `nano` | `micro` | Editor de consola moderno con ratón, pestañas y atajos universales (`Ctrl+S`, `Ctrl+Q`). |
| `vim` | `vim` | Editor profesional con One Dark Pro, TrueColor y resaltado Python completo. |

---

## 6. Atajos FZF Inteligentes

* <kbd>Ctrl</kbd> + <kbd>T</kbd> : Busca cualquier archivo en el directorio actual con **previsualización de código en vivo a la derecha** (`batcat`).
* <kbd>Alt</kbd> + <kbd>C</kbd> : Busca y salta interactivamente a cualquier subcarpeta con **árbol visual en vivo** (`eza`).
* <kbd>Ctrl</kbd> + <kbd>R</kbd> : Búsqueda interactiva en el historial de comandos de Bash.

---

## 7. Mantenimiento y Recuperación

* **Limpieza de RAM en WSL**: Ejecuta `clean-ram` para purgar cachés del kernel Linux y sincronizar discos.
* **Cierre forzado de procesos**: Ejecuta `fkill` para abrir un menú FZF y matar procesos bloqueados.
* **Rollback del Perfil**: Si deseas reinstalar o simular:
  ```bash
  python3 setup_terminal_pro.py --dry-run
  ```
