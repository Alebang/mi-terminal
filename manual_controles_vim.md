# ⚡ ALEXTEC // MANUAL DEFINITIVO DE CONTROLES VIM (NETRUNNER CHEATSHEET)

> Guía exhaustiva de referencia rápida y avanzada para **Vim** y **Neovim**. Diseñada para dominar la edición modal con velocidad cibernética, latencia cero y precisión de cirujano.

---

## 📑 Índice de Navegación Rápida
1. [La Filosofía Modal de Vim](#1-la-filosofía-modal-de-vim)
2. [Movimientos y Navegación (Motion)](#2-movimientos-y-navegación-motion)
3. [Modos de Inserción y Edición Rápida](#3-modos-de-inserción-y-edición-rápida)
4. [La Gramática de Vim: Operadores + Text Objects](#4-la-gramática-de-vim-operadores--text-objects)
5. [Copiar, Cortar, Pegar y Registros](#5-copiar-cortar-pegar-y-registros)
6. [Búsqueda y Reemplazo Avanzado](#6-búsqueda-y-reemplazo-avanzado)
7. [Modo Visual y Bloque Columnar (Multi-cursor)](#7-modo-visual-y-bloque-columnar-multi-cursor)
8. [Ventanas (Splits), Pestañas y Buffers](#8-ventanas-splits-pestañas-y-buffers)
9. [Gestión de Archivos, Guardado y Salida](#9-gestión-de-archivos-guardado-y-salida)
10. [Chuleta Resumen de Bolsillo (Cheat Sheet)](#10-chuleta-resumen-de-bolsillo-cheat-sheet)

---

## 1. La Filosofía Modal de Vim

A diferencia de los editores convencionales (donde siempre estás escribiendo texto), Vim funciona como una máquina de estados:

| Modo | Tecla de Entrada | Indicador | Propósito |
| :--- | :--- | :--- | :--- |
| **Normal** | `Esc` o `Ctrl + [` | *(vacío o NORMAL)* | Navegar, moverte y ejecutar comandos de edición. |
| **Insertar** | `i`, `a`, `o`, `I`, `A`, `O` | `-- INSERT --` | Escribir texto nuevo como en cualquier editor común. |
| **Visual** | `v` (carácter), `V` (línea), `Ctrl + v` (bloque) | `-- VISUAL --` | Seleccionar texto para aplicar transformaciones. |
| **Línea de Comandos (Ex)** | `:` | `:` en la base | Guardar, buscar, sustituir, configurar el editor. |
| **Reemplazo** | `R` | `-- REPLACE --` | Sobrescribir caracteres uno a uno. |

> [!TIP]
> **Regla de oro de Vim:** Pasa el 90% del tiempo en **Modo Normal**. Solo entra a **Insertar** cuando tengas claro lo que vas a escribir, y vuelve de inmediato a Normal con `Esc` o `Ctrl + [`.

---

## 2. Movimientos y Navegación (Motion)

Los movimientos no solo mueven el cursor, también actúan como parámetros para comandos de borrado, cambio y copia.

### Navegación Elemental (Home Row)
* `h` : Izquierda
* `j` : Abajo
* `k` : Arriba
* `l` : Derecha

### Saltos por Palabras
* `w` : Salta al **inicio** de la siguiente palabra.
* `W` : Salta al inicio de la siguiente palabra (ignorando símbolos/puntuación).
* `b` : Salta hacia **atrás** al inicio de la palabra previa.
* `B` : Salta hacia atrás al inicio de la palabra previa (ignorando símbolos).
* `e` : Salta al **final** de la palabra actual/siguiente.
* `E` : Salta al final de la palabra (ignorando símbolos).
* `ge` : Salta al final de la palabra anterior.

### Navegación dentro de la Línea
* `0` : Salta al primer carácter absoluto de la línea (columna 0).
* `^` : Salta al primer carácter **no blanco** (ignora sangría/espacios).
* `$` : Salta al final de la línea.
* `g_` : Salta al último carácter visible (no blanco) de la línea.
* `f<carácter>` : Salta hacia adelante al próximo `<carácter>` de la línea. *(Ej: `f"` va a la comilla)*.
* `F<carácter>` : Salta hacia atrás al `<carácter>` previo.
* `t<carácter>` : Salta hasta **justo antes** del `<carácter>` (*"till"*).
* `T<carácter>` : Salta hacia atrás hasta justo después del `<carácter>`.
* `;` : Repite el último salto de `f`, `F`, `t` o `T` hacia adelante.
* `,` : Repite el último salto de `f`, `F`, `t` o `T` hacia atrás.

### Saltos Verticales y de Pantalla
* `gg` : Salta al **inicio del archivo** (línea 1).
* `G` : Salta al **final del archivo** (última línea).
* `:<número>` o `<número>G` : Salta directamente a la línea `<número>` *(Ej: `42G` o `:42`)*.
* `H` : Salta a la línea superior de la pantalla (*High*).
* `M` : Salta a la línea central de la pantalla (*Middle*).
* `L` : Salta a la línea inferior de la pantalla (*Low*).
* `Ctrl + d` : Desplaza la pantalla media página hacia abajo (*Down*).
* `Ctrl + u` : Desplaza la pantalla media página hacia arriba (*Up*).
* `Ctrl + f` : Desplaza la pantalla una página entera hacia abajo (*Forward*).
* `Ctrl + b` : Desplaza la pantalla una página entera hacia arriba (*Backward*).
* `zz` : Centra la pantalla en la posición actual del cursor.
* `zt` : Coloca la línea actual en la parte superior (*Top*).
* `zb` : Coloca la línea actual en la parte inferior (*Bottom*).

### Búsqueda de Coincidencias y Saltos Estructurales
* `%` : Salta al paréntesis, corchete o llave correspondiente `()`, `[]`, `{}`.
* `*` : Busca y salta a la **siguiente aparición** de la palabra bajo el cursor.
* `#` : Busca y salta a la **aparición anterior** de la palabra bajo el cursor.
* `Ctrl + o` : Salta a tu posición **anterior** en el historial de saltos (*Jump List*).
* `Ctrl + i` : Salta a tu posición **siguiente** en el historial de saltos.

---

## 3. Modos de Inserción y Edición Rápida

### Entrar en Modo Insertar
| Comando | Dónde empieza a escribir |
| :--- | :--- |
| `i` | Justo **antes** del cursor actual. |
| `a` | Justo **después** del cursor actual (*append*). |
| `I` | Al **inicio** de la línea (tras la sangría). |
| `A` | Al **final** absoluto de la línea. |
| `o` | Abre una nueva línea **debajo** y entra en inserción. |
| `O` | Abre una nueva línea **arriba** y entra en inserción. |
| `s` | Borra el carácter bajo el cursor y entra en inserción (*substitute*). |
| `S` | Borra la **línea entera** y entra en inserción respetando la sangría. |
| `C` | Borra desde el cursor hasta el final de la línea y entra en inserción. |

### Atajos Útiles DENTRO del Modo Inserción
* `Ctrl + h` : Borra el carácter anterior (equivalente a Backspace).
* `Ctrl + w` : Borra la palabra anterior completa.
* `Ctrl + u` : Borra desde el cursor hasta el inicio de la línea.
* `Ctrl + [` : Sale inmediatamente a Modo Normal (sin alejar la mano del teclado).

---

## 4. La Gramática de Vim: Operadores + Text Objects

La verdadera potencia de Vim es que funciona como un lenguaje con **Verbos (Operadores)** y **Sustantivos (Objetos de texto)**:

$$\text{Acción} = \text{Operador} + \text{Modificador} + \text{Objeto de Texto}$$

### Los Verbos (Operadores)
* `d` : Borrar / Cortar (*Delete*)
* `c` : Cambiar (Borra y entra automáticamente en Modo Inserción)
* `y` : Copiar (*Yank*)
* `v` : Seleccionar (*Visual*)
* `>` : Aumentar sangría
* `<` : Reducir sangría
* `=` : Auto-formatear sangría según el lenguaje

### Modificadores de Objeto
* `i` : **Inner** (Dentro del objeto, sin incluir los delimitadores).
* `a` : **Around** / **A** (Incluye el objeto y los espacios o delimitadores).

### Los Sustantivos (Text Objects)
* `w` : Palabra (*word*)
* `s` : Oración (*sentence*)
* `p` : Párrafo (*paragraph*)
* `"`, `'`, `` ` `` : Cadenas entre comillas dobles, simples o backticks.
* `(`, `)`, `b` : Paréntesis.
* `[`, `]` : Corchetes.
* `{`, `}`, `B` : Llaves de bloques de código.
* `t` : Etiquetas HTML/XML (*tags* como `<div>...</div>`).

### ⚡ Ejemplos Prácticos de Alto Rendimiento

| Combinación | Significado y Efecto |
| :--- | :--- |
| `ci"` | **Change inside quotes:** Borra el texto dentro de las comillas y te deja escribiendo. |
| `di(` o `dib` | **Delete inside parentheses:** Borra los parámetros de una función. |
| `da{` | **Delete around braces:** Borra una función o bloque `{}` completo incluyendo las llaves. |
| `cit` | **Change inside tag:** Borra el contenido de una etiqueta HTML `<h1>...</h1>`. |
| `dat` | **Delete around tag:** Borra la etiqueta HTML completa con todo su contenido. |
| `yap` | **Yank around paragraph:** Copia el párrafo o bloque de código actual. |
| `c3w` | **Change 3 words:** Borra las siguientes 3 palabras y entra en inserción. |
| `d$` o `D` | Borra desde el cursor hasta el final de la línea. |
| `d0` | Borra desde el cursor hasta el inicio de la línea. |
| `gUiw` | Pasa la palabra actual a **MAYÚSCULAS** (*uppercase*). |
| `guiw` | Pasa la palabra actual a **minúsculas** (*lowercase*). |

---

## 5. Copiar, Cortar, Pegar y Registros

En Vim, todo lo que borras con `d`, `c`, `s` o `x` se guarda automáticamente en el portapapeles interno.

### Operaciones Básicas
* `yy` : Copia la línea actual completa.
* `y$` : Copia desde el cursor hasta el final de la línea.
* `dd` : Corta/borra la línea actual completa.
* `x` : Borra el carácter bajo el cursor (*Del*).
* `X` : Borra el carácter a la izquierda del cursor (*Backspace*).
* `p` : Pega **después** del cursor (o debajo de la línea actual).
* `P` : Pega **antes** del cursor (o encima de la línea actual).

### Deshacer y Repetir
* `u` : **Deshacer** la última acción (*Undo*).
* `Ctrl + r` : **Rehacer** la acción deshecha (*Redo*).
* `.` *(punto)* : **El comando maestro:** Repite exactamente la última modificación que hiciste.
* `U` : Restaura la línea completa a su estado inicial.

### Registros y Portapapeles del Sistema
Vim tiene múltiples "cajones" (registros) identificados por `"`.

* `"+y` : Copia el texto seleccionado al **Portapapeles de Windows / Sistema operativo**.
* `"+p` : Pega el contenido del **Portapapeles del Sistema** dentro de Vim.
* `"0p` : Pega lo último que copiaste con `y` (ignora los borrados accidentales de `d`).
* `"_d` : Borra enviando al "agujero negro" (no sobreescribe tu portapapeles).
* `:reg` : Muestra el contenido de todos los registros en memoria.

---

## 6. Búsqueda y Reemplazo Avanzado

### Búsqueda Interactiva
* `/patrón` : Busca hacia adelante.
* `?patrón` : Busca hacia atrás.
* `n` : Salta a la **siguiente** coincidencia en la misma dirección.
* `N` : Salta a la coincidencia en la dirección opuesta.
* `:noh` : Limpia el resaltado de color de la búsqueda (*no highlight*).

### Sustitución Global (`:substitute`)
Sintaxis: `:[rango]s/[buscar]/[reemplazar]/[flags]`

```vim
" Reemplazar la primera aparición en la línea actual:
:s/antiguo/nuevo/

" Reemplazar todas las apariciones en la línea actual:
:s/antiguo/nuevo/g

" Reemplazar en TODO el archivo:
:%s/antiguo/nuevo/g

" Reemplazar en todo el archivo pidiendo confirmación interactiva en cada una:
:%s/antiguo/nuevo/gc

" Reemplazar sólo entre las líneas 10 y 50:
:10,50s/antiguo/nuevo/g

" Reemplazar respetando o ignorando mayúsculas/minúsculas:
:%s/antiguo/nuevo/gi
```

---

## 7. Modo Visual y Bloque Columnar (Multi-cursor)

El Modo Visual permite resaltar texto y aplicar cualquier operador (`d`, `c`, `y`, `>`, `<`) sobre el bloque.

* `v` : Modo Visual estándar (carácter a carácter).
* `V` : Modo Visual de **Línea completa**.
* `Ctrl + v` : **Modo Bloque Visual Columnar** (el "multi-cursor" nativo de Vim).
* `o` : Dentro del modo visual, salta al extremo opuesto de la selección.

### 🚀 Truco Maestro: Edición Columnar en Bloque (Multi-cursor)
Para insertar comentarios (`#` o `//`) al inicio de 10 líneas a la vez:
1. Coloca el cursor al inicio de la primera línea.
2. Pulsa **`Ctrl + v`**.
3. Baja con **`j`** hasta abarcar las 10 líneas.
4. Pulsa **`Shift + I`** (I mayúscula).
5. Escribe tu texto (ejemplo: `# ` o `// `).
6. Pulsa **`Esc`** (espera medio segundo y se replicará en todas las líneas automáticamente).

---

## 8. Ventanas (Splits), Pestañas y Buffers

### División de Pantalla (Splits)
* `:sp` o `Ctrl + w s` : Divide la ventana **horizontalmente**.
* `:vsp` o `Ctrl + w v` : Divide la ventana **verticalmente**.
* `Ctrl + w h` : Mueve el cursor a la ventana izquierda.
* `Ctrl + w j` : Mueve el cursor a la ventana inferior.
* `Ctrl + w k` : Mueve el cursor a la ventana superior.
* `Ctrl + w l` : Mueve el cursor a la ventana derecha.
* `Ctrl + w =` : Iguala el tamaño de todas las ventanas abiertas.
* `Ctrl + w q` o `:q` : Cierra la ventana activa.
* `Ctrl + w _` : Maximiza la ventana activa verticalmente.
* `Ctrl + w |` : Maximiza la ventana activa horizontalmente.

### Pestañas (Tabs)
* `:tabnew [archivo]` : Abre una nueva pestaña en blanco o con un archivo.
* `gt` o `:tabnext` : Salta a la pestaña siguiente.
* `gT` o `:tabprev` : Salta a la pestaña anterior.
* `<número>gt` : Salta a la pestaña número `<número>`.
* `:tabclose` : Cierra la pestaña actual.

### Buffers (Archivos en Memoria)
* `:ls` o `:buffers` : Lista todos los archivos abiertos en memoria.
* `:b <nombre_o_número>` : Salta directamente a ese buffer.
* `:bn` : Salta al buffer siguiente (*next*).
* `:bp` : Salta al buffer anterior (*previous*).
* `:bd` : Cierra el buffer actual sin salir de Vim (*delete*).

---

## 9. Gestión de Archivos, Guardado y Salida

| Comando | Acción |
| :--- | :--- |
| `:w` | Guardar cambios (*write*). |
| `:w <nuevo_nombre>` | Guardar como un archivo nuevo. |
| `:w !sudo tee %` | Guardar forzando permisos de superusuario en archivos de solo lectura. |
| `:q` | Salir (falla si hay cambios sin guardar). |
| `:q!` | Salir descartando todos los cambios sin guardar (*forzado*). |
| `:wq` o `:x` | Guardar y salir. |
| `ZZ` | Atajo en Modo Normal para guardar y salir inmediatamente. |
| `ZQ` | Atajo en Modo Normal para salir sin guardar inmediatamente. |
| `:e <ruta>` | Abrir/editar otro archivo (*edit*). |
| `:e!` | Recargar el archivo actual desde el disco descartando cambios no guardados. |
| `:!comando` | Ejecutar un comando de la terminal sin salir de Vim *(Ej: `:!git status`)*. |
| `:r !comando` | Ejecuta un comando e **inserta su salida** directamente en tu archivo actual. |

---

## 10. Chuleta Resumen de Bolsillo (Cheat Sheet)

```text
┌───────────────────────────────────────────────────────────────────┐
│                  :: VIM NETRUNNER CHEAT SHEET ::                  │
├─────────────────────────────────┬─────────────────────────────────┤
│ [ NAVEGACIÓN ]                  │ [ ACCIONES Y EDICIÓN ]          │
│  h/j/k/l : ← ↓ ↑ →              │  i / a   : Insertar / Añadir    │
│  w / b   : Palabra sig / ant    │  I / A   : Inicio / Fin línea   │
│  0 / $   : Inicio / Fin línea   │  o / O   : Línea abajo/arriba   │
│  gg / G  : Inicio / Fin arch.   │  dd / yy : Cortar / Copiar lin  │
│  {N}G    : Ir a línea {N}       │  p / P   : Pegar tras / antes   │
│  %       : Salta a pareja ()[]  │  u / C-r : Deshacer / Rehacer   │
│  f{c}    : Salta a caracter {c} │  .       : Repetir acción       │
├─────────────────────────────────┼─────────────────────────────────┤
│ [ OBJETOS DE TEXTO ]            │ [ VISUAL Y BLOQUE ]             │
│  ci"     : Cambia dentro ""     │  v       : Selección caracter   │
│  ci( / { : Cambia dentro ()/{}  │  V       : Selección de línea   │
│  cit     : Cambia dentro tag    │  Ctrl+v  : Bloque columnar      │
│  diw     : Borra palabra        │  Shift+I : Escribir en bloque   │
│  yap     : Copia párrafo        │  > / <   : Sangría / Indentar   │
│  c$ / dG : Cambia/Borra a fin   │  "+y     : Copiar al portapap.  │
├─────────────────────────────────┼─────────────────────────────────┤
│ [ BÚSQUEDA Y SUSTITUCIÓN ]      │ [ COMANDOS Y VENTANAS ]         │
│  /{pat}  : Buscar patrón        │  :w / :q : Guardar / Salir      │
│  n / N   : Siguiente / Ant.     │  :wq/:q! : Salir ok / forzado   │
│  *       : Busca pal. cursor    │  :sp/:vsp: Split horiz/vert     │
│  :%s/a/b/g  : Reemplazar todo   │  C-w dir : Moverse de split     │
│  :%s/a/b/gc : Reemplazo p/paso  │  :e {f}  : Abrir archivo        │
└─────────────────────────────────┴─────────────────────────────────┘
```
