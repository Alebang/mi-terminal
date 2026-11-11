# ⚡ ALEXTEC // MI TERMINAL (Cyberpunk Netrunner Setup)

Repositorio personal para desplegar y sincronizar mi entorno de terminal **Cyberpunk Netrunner** en cualquier ordenador nuevo (Windows 11 + WSL, Linux nativo o servidores en la nube).

---

## 🚀 Despliegue en un Equipo Nuevo

### 1. En Windows 11 (con WSL Ubuntu)
Abre PowerShell o Windows Terminal y ejecuta:

```powershell
git clone https://github.com/Alebang/mi-terminal.git
cd mi-terminal
python setup_terminal_v3_1.py
```

> **¿Qué hace de forma 100% automática?**
> * Descarga e instala las fuentes **`JetBrainsMono Nerd Font`** en Windows si no están.
> * Configura Windows Terminal con la paleta de colores Cyberpunk, ligaduras de código y el tamaño calibrado (128x32).
> * Copia y activa el fondo animado `lofi_city_skyline.gif` desde la carpeta `assets/` directamente en Windows Terminal.
> * Instala en WSL: `eza`, `batcat`, `micro`, `glow`, `lazygit`, `lazydocker`, `starship`, `ble.sh`, `zoxide`, `fzf`, `fastfetch` y `grc`.
> * Configura el bootloader animado *typewriter* y silencia el MOTD genérico.

---

### 2. En Linux Nativo (Ubuntu / Debian / derivados)
Abre tu consola de Linux y ejecuta:

```bash
git clone https://github.com/Alebang/mi-terminal.git
cd mi-terminal
python3 setup_terminal_v3_1.py
# (o directamente: bash setup_terminal_v3_1.py)
```

---

### 3. En Servidores / Google Cloud (Debian 13 Headless)
Para instancias remotas de cómputo en la nube (sin interfaz gráfica ni Windows):

```bash
git clone https://github.com/Alebang/mi-terminal.git
cd mi-terminal
python3 setup_terminal_gcloud.py
```

---

### 4. Edición Studio Slate Pro (V4.0 // Profesional & Zero-Latency)
Para entornos de desarrollo profesional, presentaciones técnicas e ingeniería de sistemas sin fatiga visual:

```powershell
python setup_terminal_pro.py
# O con fondo sólido (sin acrílico): python setup_terminal_pro.py --solid
# En WSL / Linux nativo: python3 setup_terminal_pro.py --wsl
```

---

### 5. Edición Turbo (Linux-First // Zero-Latency para Portátiles)
Para portátiles o equipos donde busques la experiencia de una terminal Linux pura, latencia cero en el prompt y arranque instantáneo:

```powershell
python terminal_turbo.py
# O en WSL / Linux: python3 terminal_turbo.py --wsl
```

---

## 📂 Archivos del Proyecto

| Archivo | Propósito |
| :--- | :--- |
| **`setup_terminal_pro.py`** | **Edición Studio Pro (Recomendada Pro):** Arquitectura modular, paleta **Clay Slate**, guardia POSIX, bimodal (`cdw`, `cdd`, `cdp`, `cdev`), `weather`/`clock`/`matrix` con la paleta, instalación idempotente, copias de seguridad automáticas y reversión (`--rollback`, `--rollback-original`, `--dry-run`). |
| **`setup_terminal_pro_gcloud.py`** | **Studio Pro para instancias Google Cloud:** mismo estilo y paleta Clay Slate, pero ligero (sin `ble.sh` ni extras de escritorio) para SSH instantáneo. |
| **`manual_referencia_terminal_pro.md`** | **[Manual Completo Studio Pro](./manual_referencia_terminal_pro.md)** con guía de navegación bimodal, Starship Pro y comandos. |
| **`terminal_turbo.py`** | **Edición Turbo (Linux-First // Zero-Latency):** Versión optimizada para portátiles y flujo de trabajo Linux nativo. Arranque instantáneo (~300 ms), prompt Starship sin cuellos de botella 9P (< 20 ms), inicio en `$HOME` ext4, Git fscache y atajos de integración (`cdw`, `cdd`, `cdp`, `opgx`). |
| **`setup_terminal_v3_1.py`** | **Instalador Cyberpunk estándar:** Edición con bootloader animado, prompt Starship extendido, paleta eza ampliada y fondo skyline desplegable. |
| **`setup_terminal_V3.py`** | Instalador master de referencia Cyberpunk V3. |
| **`setup_terminal_gcloud.py`** | Instalador exclusivo para servidores Debian 13 en la nube de Google Cloud (con alias `fd`, FZF completion y telemetría orbital). |
| **`assets/lofi_city_skyline.gif`** | Fondo animado original que el instalador despliega automáticamente en Windows Terminal. |
| **`manual_referencia_super_terminal_v3.md`** | **[Manual Completo de Referencia V3](./manual_referencia_super_terminal_v3.md)** con todos los atajos, comandos y utilidades. |
| **`manual_controles_vim.md`** | **[Guía de Controles Vim](./manual_controles_vim.md)**: manual exhaustivo de atajos, gramática modal, text objects, splits y cheat sheet. |

---

## 📑 Atajos Rápidos de Uso Frecuente

| Comando | Acción |
| :--- | :--- |
| `z <carpeta>` | Salto inteligente a cualquier directorio habitual sin escribir rutas largas. |
| `..`, `...`, `....` | Retroceso rápido de 1, 2 o 3 niveles de carpetas. |
| `Ctrl + R` | Búsqueda difusa interactiva en todo el historial con FZF. |
| `Ctrl + T` | Selector difuso de archivos con previsualización en vivo en `batcat`. |
| `Alt + C` | Selector difuso de carpetas con previsualización en árbol en `eza`. |
| `lg` | Panel visual interactivo de Git (`lazygit`). |
| `lzd` | Panel interactivo de contenedores Docker (`lazydocker`). |
| `app <nombre>` | Abre cualquier programa o juego de Windows desde la terminal (`app code .`, `app spotify`, etc.). |
| `cdw` | Salto directo a la carpeta personal de Windows (`C:\Users\<user>`). |
| `cdd` | Salto directo a la carpeta de Descargas de Windows (`Downloads`). |
| `cdp` | Salto directo a repositorios/proyectos de GitHub en Windows (`Documents/GitHub`). |
| `opgx` | Abre el navegador Opera GX instantáneamente desde la terminal. |
| `cheat <cmd>` / `tldr` | Chuletas interactivas offline con ejemplos prácticos de cualquier comando. |
| `fkill` | Selector difuso para cerrar procesos del sistema. |
| `extract <archivo>` | Descompresor universal automático (`.zip`, `.tar.gz`, `.7z`, `.rar`, etc.). |
| `clean-ram` | Libera la memoria caché de WSL y se la devuelve a Windows. |
| `matrix`, `netrunner` | Lluvia digital Cyberpunk continua (`-u 7`). |

👉 Para ver la documentación detallada con diagramas de flujo y explicaciones de cada herramienta, consulta el **[Manual Definitivo de Referencia](./manual_referencia_super_terminal_v3.md)**.
