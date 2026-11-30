# 05 — Teclado

Este documento describe el teclado del CID-7205 / SM-7213 a partir de tres
fuentes: el código del BIOS `2716_95.BIN`, las tablas de traducción
incluidas en la ROM y las fotografías del teclado. Distingue en todo
momento entre lo **confirmado por el código**, lo **muy probable** por la
posición física y lo que es **hipótesis**.

---

## 1. Resumen

| Elemento | Valor | Certeza |
|---|---|---|
| Controlador | Intel 8279 o clon KR580VV79 | Muy probable |
| Puertos | `74h` datos/FIFO, `75h` estado/comando | Confirmado por el código |
| Matriz | Hasta 8×8 = 64 posiciones | Confirmado por el uso del 8279 |
| Código de tecla | 6 bits (0-63) + D6 Shift + D7 Ctrl | Confirmado |
| Tabla latina | `07B6h`, 64 bytes | Confirmado |
| Tabla cirílica | `077Ah`, 60 bytes | Confirmado |
| Selección de tabla | Strap `6Eh` bit 3 (8255 PC3) | Confirmado |
| Modificadores | Shift y Ctrl por el 8279; Caps Lock por `6Ch` bit 2 | Confirmado |
| Teclas especiales | Flechas, SCR, COPY, PF1-PF3 | Confirmado por el código |
| Teclado fotografiado | Variante cirílica ЙЦУКЕН, reducida | Confirmado por las fotos |
| Expansión | 18 posiciones vacías (4×4 + 2) | Confirmado por las fotos |
| Conector | IDC azul, 2×17 o 2×20 (sin medir) | Probable |

---

## 2. El controlador 8279

### 2.1 Puertos y secuencia de arranque

El BIOS inicializa el controlador en `KBD_INIT` (`007Ah`) escribiendo en
`75h`:

```
OUT (75h), 02h
OUT (75h), 34h
OUT (75h), 40h
OUT (75h), E0h
```

La secuencia está **confirmada** por el código. La interpretación de cada
byte es **probable**, porque el 7213 usa el 8279 en un modo particular:
solo como teclado, sin display de 7 segmentos.

| Byte | Interpretación probable |
|---:|---|
| `02h` | Modo teclado/display: matriz explorada de 8×8, display de 32 caracteres |
| `34h` | Borrado del display / FIFO |
| `40h` | Dirección de display 0 |
| `E0h` | Fin de interrupción / habilitación (semántica exacta sin confirmar) |

Después del arranque, el BIOS lee el estado en `75h` y el dato en `74h`:

```
IN A,(75h)      ; estado
AND 07h         ; bits 2-0 = número de teclas en la FIFO
...
IN A,(74h)      ; dato: D5-D0 código, D6 Shift, D7 Ctrl
```

El 8279 tiene una FIFO de 8 teclas y genera una interrupción cuando hay al
menos una. La interrupción llega al Z80 por la línea de teclado del 8255
(`6Ch` bit 5) y se atiende en `IRQ` (`0038h`):

```
IN A,(6Ch)
RLCA
JP C,VIDEO_IRQ    ; bit 7: video
RLCA
JP C,UART_IRQ     ; bit 6: UART
JP KBD_IRQ        ; si no, teclado
```

### 2.2 Formato del dato

| Bits | Contenido |
|---:|---|
| `D5-D0` | Código de tecla (0-63) |
| `D6` | Shift pulsado |
| `D7` | Ctrl pulsado |

El código de 6 bits es el índice de las tablas de traducción. **No** es el
código ASCII: la tabla convierte el código de exploración en el carácter
que se envía a la UART.

### 2.3 Mayúsculas y reset

* **Caps Lock** no pasa por el 8279. Es un interruptor separado que el
  BIOS lee en `6Ch` bit 2, **activo en bajo** (0 = Caps Lock activado).
* **Shift** y **Ctrl** sí entran al 8279 y se codifican en D6/D7.
* **RESET** (`СБР/RESET`) es un reset de hardware: reinicia la CPU y vuelve
  al vector `0000h`. No ocupa una posición de la matriz ni genera un código
  de teclado.
* La tecla **AP 2/ESC** es la posición 0 de la matriz y envía ESC. La
  función AP 2 no aparece en este BIOS; se documenta como **no
  implementada** (véase `01_historia_y_contexto.md`, §3.4).

---

## 3. Las dos tablas de traducción

El BIOS contiene dos tablas:

| Tabla | Dirección | Longitud | Variante |
|---|---|---:|---|
| Latina | `07B6h` | 64 bytes | Fuente banco 0, teclado QWERTY |
| Cirílica | `077Ah` | 60 bytes | Fuente banco 1, teclado ЙЦУКЕН |

La tabla se elige en `KBD_TABLE` (`0274h`) leyendo el strap `6Eh` bit 3:

```
IN A,(6Eh)
AND 08h
LD HL,07B6h      ; latina
JP Z,...
LD HL,077Ah      ; cirílica
```

El mismo bit selecciona el banco del generador de caracteres
(`04_video_y_caracteres.md`, §5). Por eso la variante latina usa a la vez
la fuente latina y la tabla latina, y la cirílica usa la fuente cirílica y
la tabla cirílica. **No** son dos modos independientes que se puedan
combinar libremente en el hardware de serie.

### 3.1 La tabla latina y la tabla cirílica no son el mismo teclado

Las dos tablas no son simplemente la traducción de los mismos keycaps a
dos alfabetos. La comparación de los códigos de la fila superior lo
demuestra:

| Código | Tabla latina | Tabla cirílica |
|---:|---|---|
| 2 | `1` | `;` |
| 12 | `2` | `1` |
| 16 | `3` | `2` |
| 20 | `4` | `3` |
| 24 | `5` | `4` |
| 28 | `6` | `5` |
| 32 | `7` | `6` |
| 36 | `8` | `7` |
| 40 | `9` | `8` |
| 44 | `0` | `9` |
| 48 | `-` | `0` |
| 52 | `~` | `-` |

La tabla cirílica tiene una tecla más en la fila superior (`;`) y por eso
los dígitos van un paso desplazados respecto a la latina. Eso coincide
exactamente con el teclado fotografiado, cuya fila superior es:

```
; +   1 !   2 "   3 #   4 ¤   5 %   6 &   7 /   8 (   9 )   0   - =
```

La tabla latina, en cambio, empieza en `1` y no tiene la tecla `;`. Es
coherente con un teclado latino QWERTY de 64 posiciones, sin la tecla
extra. La interpretación **muy probable** es que el BIOS soporte dos
variantes físicas de teclado:

* **Variante latina:** teclado QWERTY, tabla `07B6h`, fuente banco 0.
* **Variante cirílica:** teclado ЙЦУКЕН, tabla `077Ah`, fuente banco 1.

La hipótesis alternativa —que la tabla cirílica sea la misma matriz con un
error de un paso en los dígitos— es posible, pero menos probable: el
desplazamiento es sistemático y coincide con la tecla `;` que sí existe en
la foto. Se marca como **muy probable**, no como confirmado, porque no se
ha medido la matriz eléctrica ni se ha probado un teclado latino.

### 3.2 Las leyendas latinas de las teclas cirílicas

Las teclas del teclado fotografiado llevan dos leyendas: la cirílica
principal y una latina pequeña. Esa leyenda latina es la **transliteración
JCUKEN** (`Й/J`, `Ц/C`, `У/U`, `Ф/F`, ...), no la salida del modo latino.
En la variante cirílica, el BIOS nunca usa la tabla latina; la leyenda
latina es solo una ayuda de identificación para el operador.

Ejemplos de la diferencia:

| Tecla cirílica | Leyenda latina | Salida real en variante cirílica |
|---|---|---|
| `Й` | `J` | `й` (KOI-7 `6Ah`) |
| `Ф` | `F` | `ф` (KOI-7 `66h`) |
| `Я` | `Q` | `я` (KOI-7 `71h`) |
| `Ж` | `V` | `ж` (KOI-7 `76h`) |
| `Х` | `H` | `х` (KOI-7 `68h`) |
| `—` (código 55) | — (sin leyenda latina) | `Ъ` (KOI-7 `5Fh`) |

La salida real es la de la tabla cirílica, no la letra latina impresa.
La tecla `—` es la única posición libre para el código 55; su rótulo no
coincide con la salida `Ъ`, por lo que la asignación se marca **probable**
(véase §8.1).

---

## 4. Tabla completa de códigos

### 4.1 Códigos especiales y de control (0-8, 56-63)

| Código | Hex | Latina | Cirílica | Tecla física | Nota |
|---:|---:|---|---|---|---|
| 0 | `00h` | ESC | ESC | `AP 2/ESC` | Envía `1Bh` |
| 1 | `01h` | TAB | TAB | `⇥ (TAB)` | Envía `09h` |
| 2 | `02h` | `1` | `;` | `1` / `;+` | Depende de la variante |
| 3 | `03h` | — | — | `СБТ/SCR` | Scroll/página; el byte de tabla no se usa |
| 4 | `04h` | ESC P | ESC P | PF1 (sin rótulo) | El parser lo ignora; véase §6.3 |
| 5 | `05h` | ESC Q | ESC Q | PF2 (sin rótulo) | El parser lo ignora; véase §6.3 |
| 6 | `06h` | ESC R | ESC R | PF3 (sin rótulo) | El parser lo ignora; véase §6.3 |
| 7 | `07h` | espacio | espacio | Barra espaciadora | `20h` |
| 8 | `08h` | — | — | `ПЧ/COPY` | Print Screen; el byte de tabla no se usa |
| 56 | `38h` | BS | BS | `ВШ/BS` | `08h` |
| 57 | `39h` | LF | LF | `⇤` | `0Ah`; asignación **hipotética** por eliminación (véase §8.1) |
| 58 | `3Ah` | CR | CR | `↵` (Enter) | `0Dh` |
| 59 | `3Bh` | DEL | DEL | `ЗБ/DEL` | `7Fh` |
| 60 | `3Ch` | ESC A | ESC A | Flecha arriba | `1Bh 41h` |
| 61 | `3Dh` | ESC B | ESC B | Flecha abajo | `1Bh 42h` |
| 62 | `3Eh` | ESC D | ESC D | Flecha izquierda | `1Bh 44h` |
| 63 | `3Fh` | ESC C | ESC C | Flecha derecha | `1Bh 43h` |

Las flechas usan el orden `A, B, D, C` (no `A, B, C, D`): la izquierda
envía `ESC D` y la derecha `ESC C`. Es correcto porque la tabla de
comandos ESC asigna `C` a "cursor a la derecha" y `D` a "cursor a la
izquierda" (`06_comandos_y_protocolos.md`, §4).

### 4.2 Códigos 9-55: letras, dígitos y símbolos

La tabla siguiente da la salida de las dos variantes. La columna "tecla"
se refiere al teclado cirílico fotografiado; en la variante latina la
posición física es la de un QWERTY y no se ha fotografiado.

| Código | Hex | Latina | Cirílica | Tecla cirílica |
|---:|---:|---|---|---|
| 9 | `09h` | `q` | `й` | `Й/J` |
| 10 | `0Ah` | `a` | `ф` | `Ф/F` |
| 11 | `0Bh` | `z` | `я` | `Я/Q` |
| 12 | `0Ch` | `2` | `1` | `1 !` |
| 13 | `0Dh` | `w` | `ц` | `Ц/C` |
| 14 | `0Eh` | `s` | `ы` | `Ы/Y` |
| 15 | `0Fh` | `x` | `ч` | `Ч/^` |
| 16 | `10h` | `3` | `2` | `2 "` |
| 17 | `11h` | `e` | `у` | `У/U` |
| 18 | `12h` | `d` | `в` | `В/W` |
| 19 | `13h` | `c` | `с` | `С/S` |
| 20 | `14h` | `4` | `3` | `3 #` |
| 21 | `15h` | `r` | `к` | `К/K` |
| 22 | `16h` | `f` | `а` | `А/A` |
| 23 | `17h` | `v` | `м` | `М/M` |
| 24 | `18h` | `5` | `4` | `4 ¤` |
| 25 | `19h` | `t` | `е` | `Е/E` |
| 26 | `1Ah` | `g` | `п` | `П/P` |
| 27 | `1Bh` | `b` | `и` | `И/I` |
| 28 | `1Ch` | `6` | `5` | `5 %` |
| 29 | `1Dh` | `y` | `н` | `Н/N` |
| 30 | `1Eh` | `h` | `р` | `Р/R` |
| 31 | `1Fh` | `n` | `т` | `Т/T` |
| 32 | `20h` | `7` | `6` | `6 &` |
| 33 | `21h` | `u` | `г` | `Г/G` |
| 34 | `22h` | `j` | `о` | `О/O` |
| 35 | `23h` | `m` | `ь` | `Ь/X` |
| 36 | `24h` | `8` | `7` | `7 /` |
| 37 | `25h` | `i` | `ш` | `Ш/[` |
| 38 | `26h` | `k` | `л` | `Л/L` |
| 39 | `27h` | `,` | `б` | `Б/B` |
| 40 | `28h` | `9` | `8` | `8 (` |
| 41 | `29h` | `o` | `щ` | `Щ/]` |
| 42 | `2Ah` | `l` | `д` | `Д/D` |
| 43 | `2Bh` | `.` | `ю` | `Ю/@` |
| 44 | `2Ch` | `0` | `9` | `9 )` |
| 45 | `2Dh` | `p` | `з` | `З/Z` |
| 46 | `2Eh` | `;` | `ж` | `Ж/V` |
| 47 | `2Fh` | `/` | `,` | `, <` |
| 48 | `30h` | `-` | `0` | `0` |
| 49 | `31h` | `` ` `` | `х` | `Х/H` |
| 50 | `32h` | `:` | `э` | `Э/\` |
| 51 | `33h` | `|` | `/` | `/ ?` |
| 52 | `34h` | `~` | `-` | `- =` |
| 53 | `35h` | `{` | `:` | `: *` |
| 54 | `36h` | `}` | `.` | `. >` |
| 55 | `37h` | `_` | `Ъ` | `—` (probable) |

Observaciones:

* El código `24h` (tecla `4`) produce `¤` en la fuente latina, no `$`.
  Coincide con la leyenda `4 ¤` de la tecla. Es una adaptación regional
  cubana confirmada en el generador (`04_video_y_caracteres.md`, §6).
* El código `55` produce `5Fh` = `Ъ` mayúscula en la tabla cirílica (en
  la latina, `_`). La tecla física correspondiente está rotulada `—`
  (fila 4, a la derecha de `/ ?`); es la única posición libre para este
  código, pero el rótulo no coincide con la salida. La asignación se
  marca **probable**, no confirmada. El BIOS tiene un caso especial
  `CP 5Fh` que envía el byte **sin aplicar Shift ni Caps Lock**; por eso
  Shift+`—` sigue enviando `5Fh` y no `7Fh`. La `ъ` minúscula (KOI-7
  `7Fh`) no se puede escribir con esta tecla; el generador además dibuja
  `7Fh` como una caja/relleno. Es la anomalía documentada en
  `04_video_y_caracteres.md`, §7.2.
* Los símbolos inferiores de las teclas de signos (`<`, `>`, `?`, `*`,
  `=`) son leyendas de máquina de escribir, no la salida directa del
  BIOS. La salida real es la de las columnas Latina/Cirílica: `/` (con
  `?` debajo) produce `|` en latín y `/` en cirílico; `.` (con `>`
  debajo) produce `.`; `,` (con `<` debajo) produce `,`; `: *` produce
  `:`; `- =` produce `-`.
* Las mayúsculas cirílicas `А` y `Б` no existen en el generador: los
  códigos `41h` y `42h` contienen `Э` y `З`. La tabla de teclado no puede
  corregirlo; afecta a cualquier intento de escribir `А` o `Б` en
  mayúscula.
* La tabla cirílica tiene 60 entradas (0-59). Los códigos 60-63 no se
  consultan en la tabla: `KBD_READ` los desvía antes a `SPECIAL_KEY` para
  las flechas.

---

## 5. Modificadores y traducción

### 5.1 Flujo de la interrupción de teclado

```
IRQ (0038h)
  └─ KBD_IRQ (020Dh)
       ├─ si KEY_LATCH != 0 → SPECIAL_SEND (segundo byte de ESC)
       ├─ IN (75h): FIFO vacía → OUT (75h), C2h y fin
       └─ KBD_READ (0228h)
            ├─ IN (74h): código + D6 Shift + D7 Ctrl
            ├─ códigos 4,5,6 → SPECIAL_KEY
            ├─ código 3 → KEY3 (scroll/página)
            ├─ código 8 → PRINT_SCREEN_REQ
            ├─ tabla latina o cirílica
            ├─ Ctrl → AND 1Fh
            ├─ Caps Lock / Shift
            └─ KBD_SEND → UART (5Ch)
```

### 5.2 Shift

El BIOS aplica Shift después de seleccionar el byte de la tabla:

```
si Shift = 0: byte sin cambios
si Shift = 1:
    si byte >= 40h: byte XOR 20h      ; letras → mayúsculas
    si byte <  40h:
        si byte = 30h ('0'): sin cambios
        si no: byte XOR 10h           ; dígitos/símbolos
```

Consecuencias confirmadas:

| Combinación | Resultado | Nota |
|---|---|---|
| Shift + `1` | `!` | `31h XOR 10h = 21h` |
| Shift + `4` | `¤` | `34h XOR 10h = 24h`; no `$` |
| Shift + `0` | `0` | Excepción: no cambia |
| Shift + `-` | `=` | `2Dh XOR 10h = 3Dh` |
| Shift + `;` | `+` | `3Bh XOR 10h = 2Bh` |
| Shift + `:` | `*` | `3Ah XOR 10h = 2Ah` |
| Shift + `,` | `<` | `2Ch XOR 10h = 3Ch` |
| Shift + `.` | `>` | `2Eh XOR 10h = 3Eh` |
| Shift + `/` | `?` | `2Fh XOR 10h = 3Fh` |
| Shift + `й` | `Й` | `6Ah XOR 20h = 4Ah` |
| Shift + `Ъ` | `Ъ` | Sin cambio: el caso especial `CP 5Fh` evita Shift |

La tecla `0` no lleva `=` en la foto; el `=` se obtiene con Shift+`-`,
como indica la tecla `- =`. El BIOS excluye expresamente Shift+0
(`CP 30h; JP Z,KBD_SEND`), lo que es coherente con la foto. La lectura
anterior `0 =` era incorrecta; no hay discrepancia entre la leyenda y el
firmware, sino entre una lectura previa y la foto.

### 5.3 Ctrl

Si D7 = 1, `KBD_CTRL` (`02E7h`) hace:

```
AND 1Fh
```

Es decir, conserva solo los 5 bits bajos del byte traducido. Ejemplos:

| Combinación | Byte de tabla | Resultado |
|---|---:|---:|
| Ctrl + `A` | `61h` | `01h` (SOH) |
| Ctrl + `Q` | `71h` | `11h` (XON) |
| Ctrl + `S` | `73h` | `13h` (XOFF) |
| Ctrl + `1` | `31h` | `11h` (XON) |
| Ctrl + `[` | `7Bh` | `1Bh` (ESC) |
| Ctrl + `\` | `7Ch` | `1Ch` |
| Ctrl + `]` | `7Dh` | `1Dh` |

Ctrl tiene prioridad sobre Shift: el código comprueba D7 antes de aplicar
la lógica de Shift. Si se pulsan ambos, se envía el código de control.

### 5.4 Caps Lock

Caps Lock se lee en `6Ch` bit 2, activo en bajo. En `KBD_MOD` (`02AFh`):

```
IN A,(6Ch)
AND 04h
JP NZ,KBD_SHIFT       ; bit2 = 1 → Caps Lock OFF → lógica normal de Shift
; bit2 = 0 → Caps Lock ON
IN A,(6Eh)
AND 08h
LD C,7Bh              ; latina: umbral 7Bh
JP Z,...
LD C,7Fh              ; cirílica: umbral 7Fh
...
si byte < 40h → KBD_SHIFT
si byte < C   → XOR 20h   ; fuerza mayúscula
si no         → KBD_SHIFT
```

Con Caps Lock activado:

* las letras se convierten a mayúsculas con `XOR 20h`;
* Shift **no** las devuelve a minúsculas: Caps Lock tiene prioridad;
* los dígitos y símbolos siguen la lógica normal de Shift;
* en la variante cirílica, el umbral `7Fh` deja fuera el código `7Fh`,
  que no es una letra (la tabla no lo produce; el generador lo dibuja
  como caja).

Es un comportamiento distinto del de un PC: Caps Lock no se cancela con
Shift. Está **confirmado por el código**.

---

## 6. Teclas especiales

### 6.1 Código 3: SCR (scroll/página)

La tecla `СБТ/SCR` no envía un carácter al host. En `KEY3` (`06BEh`):

* si `SCROLL_PENDING` = 0, no hace nada;
* si `SCROLL_PENDING` != 0 y Shift = 0, hace scroll up;
* si `SCROLL_PENDING` != 0 y Shift = 1, limpia la pantalla.

`SCROLL_PENDING` se activa cuando el cursor está en la última fila y el
terminal está en modo página (`PAGE_MODE` distinto de cero). En modo
normal el LF hace scroll automático y la tecla SCR no tiene efecto. Es
la tecla de "página/scroll" del terminal, no una tecla de edición.

El modo página solo lo puede activar el host con `ESC [`; el teclado no
tiene ninguna tecla que lo haga. `ESC \` lo desactiva. Es una de las
consecuencias del corrimiento del parser (véase §6.3).

### 6.2 Código 8: COPY (Print Screen)

La tecla `ПЧ/COPY` escribe `PRINT_SCREEN_REQ` (`1032h`). El bucle
principal detecta la petición y ejecuta `PRINT_SCREEN` (`055Ch`), que
envía la pantalla a la impresora por el 8255. `ПЧ` probablemente abrevia
`печать` ("imprimir"). Está **confirmado por el código**.

### 6.3 Códigos 4-6: las tres teclas sin rótulo (PF1-PF3)

La fila inferior del teclado fotografiado tiene **tres teclas sin
rótulo** a la izquierda de la barra espaciadora. El BIOS desvía los
códigos 4, 5 y 6 a `SPECIAL_KEY`, que envía `ESC` y, en la interrupción
siguiente, el byte de la tabla latina:

| Código | Secuencia | Rutina efectiva | Función |
|---:|---|---|---|
| 4 | `ESC P` | ninguna | El parser ignora la letra `P` |
| 5 | `ESC Q` | ninguna | El parser ignora la letra `Q` |
| 6 | `ESC R` | ninguna | El parser ignora la letra `R` |

La asignación física de las tres teclas a los códigos 4, 5 y 6 es una
**hipótesis muy probable**: son las únicas teclas de la matriz que no
tienen rótulo y el BIOS tiene exactamente tres códigos especiales sin
otra tecla candidata. El emulador las llama **PF1, PF2 y PF3**.

Las tres teclas están **muertas** en esta ROM. El parser de ESC resta
`41h` a la letra y descarta expresamente el rango `M-U`; las letras
`P`, `Q` y `R` caen en ese rango. Es muy probable que la intención fuera
enviar comandos de identificación y de página, pero el corrimiento del
parser las dejó sin efecto.

Los comandos que probablemente se pretendían siguen siendo accesibles
desde el **host**, con las letras que el parser sí acepta:

| Función | Secuencia efectiva | Efecto |
|---|---|---|
| Identificación | `ESC Z` | Responde `ESC / K` o `ESC / L` |
| Activar modo página | `ESC [` | `PAGE_MODE = 0Ch` (distinto de cero) |
| Desactivar modo página | `ESC \` | `PAGE_MODE = 0` |

Ninguna tecla del teclado reducido envía `ESC Z`, `ESC [` ni `ESC \`.
El modo página no se puede activar con el teclado; solo con el host.

### 6.4 Flechas

Las cuatro flechas de la fila inferior envían `ESC` + letra:

| Flecha | Código | Secuencia | Rutina |
|---|---:|---|---|
| Arriba | 60 | `ESC A` | `CURSOR_UP` |
| Abajo | 61 | `ESC B` | `CURSOR_DOWN` |
| Izquierda | 62 | `ESC D` | `CURSOR_LEFT` |
| Derecha | 63 | `ESC C` | cursor a la derecha |

El orden `A/B/D/C` es intencionado: `C` y `D` están intercambiadas
respecto al orden alfabético porque así las usa la tabla ESC.

### 6.5 BS, LF, CR y DEL

| Código | Byte | Tecla | Efecto |
|---:|---:|---|---|
| 56 | `08h` | `ВШ/BS` | Backspace: el host debe devolver `08h` para que el terminal borre |
| 57 | `0Ah` | `⇤` (hipótesis) | Line feed; asignación por eliminación |
| 58 | `0Dh` | `↵` (Enter) | Carriage return |
| 59 | `7Fh` | `ЗБ/DEL` | Delete |

El teclado no ejecuta estos caracteres localmente: los envía al host por
la UART. El terminal los interpreta cuando el host los devuelve. En modo
local, el LF hace salir del modo local (`LOCAL_TX`, `0114h`), pero eso
ocurre en el camino de recepción, no en el de teclado.

La tecla física del código 57 (LF) es, por eliminación, la rotulada
`⇤` al final de la tercera fila. El rótulo sugiere un movimiento de
cursor, pero el BIOS produce LF; no se ha verificado la función real.
Se marca como **hipótesis**. No es una posición de expansión: las 18
posiciones vacías no tienen código en esta ROM.

---

## 7. Cómo se envía el carácter

El teclado no escribe directamente en la VRAM. `KBD_SEND` (`02E9h`)
envía el byte traducido a la UART:

```
KBD_SEND:
  AND 7Fh
  LD C,A
  CALL UART_TX_CHK
  CALL UART_TX
```

`UART_TX` (`0697h`) escribe en `5Ch`. El carácter va al host; el host
debe devolverlo (eco) para que aparezca en pantalla. Si el host no hace
eco, el terminal no muestra lo tecleado. Es el comportamiento normal de
una terminal tonta.

El camino de recepción (`UART_IRQ` → buffer `1034h-1066h` → `GET_KEY` →
`CONTROL`/`ESC_OR_CHAR` → `PUT_VRAM`) es el que dibuja los caracteres.
En modo local (`DLE`), los caracteres recibidos se envían a `7Bh` en
lugar de a la VRAM, y el LF sale del modo local. Los detalles de los
comandos y del flujo XON/XOFF están en `06_comandos_y_protocolos.md`.

### 7.1 El caso especial de las teclas con ESC

Las teclas 4-6 y 60-63 necesitan dos interrupciones:

1. `SPECIAL_KEY` guarda el código en `KEY_LATCH` (`1026h`) y envía `1Bh`.
2. En la siguiente interrupción, `KBD_IRQ` ve `KEY_LATCH != 0` y llama a
   `SPECIAL_SEND`, que envía el segundo byte desde la **tabla latina**
   `07B6h` y limpia `KEY_LATCH`.

`SPECIAL_SEND` usa siempre `07B6h`, incluso en la variante cirílica. Por
eso las flechas y PF1-PF3 envían siempre letras latinas (`A/B/D/C`,
`P/Q/R`), no letras cirílicas. Está **confirmado por el código**.

### 7.2 ¿Existe un modo offline de tecleo directo?

**No en este BIOS.** No hay ninguna ruta desde la interrupción de teclado
hasta `PUT_VRAM` (`01ACh`) ni hasta la VRAM (`1080h-17FFh`). `KBD_SEND`
(`02E9h`) termina siempre en `UART_TX` (`0697h`), que escribe en el puerto
`5Ch`; el carácter va al host. El camino que dibuja en pantalla es el de
recepción: `UART_IRQ` → buffer `1034h-1066h` → `GET_KEY` →
`CONTROL`/`ESC_OR_CHAR` → `PUT_VRAM`. Por eso, sin un host que haga eco,
el terminal no muestra lo que se teclea.

El **modo local** activado por `DLE` (`10h`) no es un modo offline de
tecleo: es una ruta del camino de recepción que envía los caracteres
recibidos al puerto `7Bh` en lugar de a la VRAM, y que sale con `LF`. No
devuelve nada al host ni dibuja en pantalla.

Las únicas acciones locales del teclado son las teclas especiales:
`SCR` (`KEY3`, `06BEh`) hace scroll o limpia la pantalla si hay un scroll
pendiente, `COPY` pide imprimir la pantalla y `RESET` reinicia el
hardware. No hay edición local, cursor local ni inserción directa en
memoria. El **eco local (host)** del emulador es una comodidad para poder
usarlo sin host; no es una función del firmware.

> **Certeza:** confirmado por el código de esta ROM de 2 KB. No se puede
> descartar que otra revisión de firmware o un accesorio externo añadiera
> un modo offline, pero no hay evidencia de ello.

---

## 8. La variante reducida y la zona de expansión

### 8.1 Distribución visible

La distribución del teclado fotografiado es la estándar soviética
ЙЦУКЕН, con leyendas latinas JCUKEN. La tabla siguiente se ha levantado
**directamente de las fotos** (`teclado1.jpg`, `teclasdo2.jpg` y
`teclado_reducido_caja.jpg`), no del orden de la matriz del BIOS. Los
códigos entre paréntesis son la asignación funcional; los documentos
solo se han usado para identificar las teclas cuyo rótulo es difícil de
leer.

| Fila | Teclas de izquierda a derecha |
|---|---|
| 1 (superior) | `AP 2/ESC` (0), `; +` (2), `1 !` (12), `2 "` (16), `3 #` (20), `4 ¤` (24), `5 %` (28), `6 &` (32), `7 /` (36), `8 (` (40), `9 )` (44), `0` (48), `- =` (52), `ВШ/BS` (56), `ПЧ/COPY` (8) |
| 2 | `⇥ (TAB)` (1), `Й/J` (9), `Ц/C` (13), `У/U` (17), `К/K` (21), `Е/E` (25), `Н/N` (29), `Г/G` (33), `Ш/[` (37), `Щ/]` (41), `З/Z` (45), `Х/H` (49), `: *` (53), `↵` (58), `ЗБ/DEL` (59) |
| 3 | `УС/CTRL` (mod.), `ЗМК/LOCK` (mod.), `Ф/F` (10), `Ы/Y` (14), `В/W` (18), `А/A` (22), `П/P` (26), `Р/R` (30), `О/O` (34), `Л/L` (38), `Д/D` (42), `Ж/V` (46), `Э/\` (50), `. >` (54), `⇤` (57, hipótesis) |
| 4 | `СБТ/SCR` (3), `ВР/SHIFT` (mod.), `Я/Q` (11), `Ч/^` (15), `С/S` (19), `М/M` (23), `И/I` (27), `Т/T` (31), `Ь/X` (35), `Б/B` (39), `Ю/@` (43), `, <` (47), `/ ?` (51), `—` (55, probable), `СБР/RESET` (mod.) |
| 5 (inferior) | `PF1` (4), `PF2` (5), `PF3` (6), `Espacio` (7), `↑` (60), `↓` (61), `←` (62), `→` (63) |

Las cuatro filas principales tienen **15 teclas cada una** (60) y la
fila inferior 8; en total son **68 teclas visibles**. Cuatro de ellas no
están en la matriz explorada por el 8279:

* `CTRL` y `SHIFT` son entradas de modificador del 8279;
* `LOCK` (Caps Lock) es un interruptor separado leído por el 8255;
* `RESET` es un reset de hardware.

Quedan **64 teclas exploradas**, exactamente una por cada código 0-63.
La tecla `—` de la fila 4 es la única posición libre para el código 55;
el BIOS produce `_` en latín y `Ъ` en cirílico, pero el keycap no lleva
esa leyenda. La asignación se marca **probable**. La tecla `⇤` del
extremo de la fila 3 es la única posición libre para el código 57; el
BIOS produce LF (`0Ah`), pero el rótulo sugiere un movimiento de cursor.
La asignación se marca **hipotética**. No hay una tecla `Ъ` separada en
la fila 2: la fila 2 de la foto tiene 15 teclas y termina en `: *`,
`↵` y `ЗБ/DEL`.

### 8.2 Las 18 posiciones vacías

La placa del teclado conserva, a la derecha del bloque alfanumérico, las
posiciones para **18 teclas adicionales**: una matriz de 4×4 (16
posiciones) y dos posiciones más debajo. En el ejemplar fotografiado esas
posiciones están **vacías**: no hay switches, no hay keycaps y la
carcasa superior es una tapa ciega. No son teclas ocultas: son una
previsión de expansión de una variante superior.

![Placa del teclado sin caja: posiciones de expansión vacías](fotos/teclado_reducido_pcb.jpg)

![Zona de expansión 4×4 sin switches ni keycaps](fotos/expansion_4x4.jpg)

El 8279 puede escanear hasta 8×8 = 64 teclas, y la tabla del BIOS tiene
exactamente 64 entradas. Las 18 posiciones no tienen código en esta ROM.
La variante completa debía usar otro firmware, otro controlador o un modo
de exploración ampliado. Las hipótesis sobre su contenido (teclado
numérico 4×4, funciones PF, edición) quedan **sin confirmar**.

### 8.3 La variante completa sí existió

La variante completa no es una hipótesis de catálogo. Las fotos de la
**CID 7221** y de la **CID 7300** muestran teclados con bloque
numérico/funciones y fila de funciones. La foto de la 7300 muestra a una
operadora usándolo; la de la 7221 permite ver el bloque numérico a la
derecha y las teclas de función.

![CID 7300 con teclado completo](fotos/cid7300_teclado_completo.jpg)

![CID 7221 con teclado completo](fotos/cid7221_teclado_completo.jpg)

La información histórica sitúa en la **CID 7221 (1986)** el primer teclado
cubano con microcontrolador **Intel 8748**. Es **muy probable** que el
cambio de controlador llegara con esa generación, no con la 7205. Para la
7205/7213 documentada aquí, la variante reducida es la única confirmada
por las fotos y por el BIOS de 2 KB; la completa se documenta como
existente en la familia, pero sin firmware ni mapa de teclas verificados.
Véase `01_historia_y_contexto.md`, §3.10 y §5.

### 8.4 Conector

El teclado se une a la placa principal mediante un cable plano con
conector IDC azul y franja roja de pin 1. El extremo del teclado va
soldado directamente a la placa, que lleva la marca `IMP-3`. El número
exacto de pines no se ha medido; visualmente es compatible con 2×17 o
2×20. Se marca como **probable**.

![Conector IDC azul y cable plano del teclado](fotos/conector_teclado.jpg)

---

## 9. El teclado en el emulador

El emulador reproduce la matriz y las tablas del BIOS. En la versión web, el
teclado virtual está en la carcasa y el panel lateral tiene la pestaña
**Teclado**; en la versión Python, `emu_gui.py` ofrece botones para las
teclas especiales y las tres PF. En ambos, el teclado físico del PC se
captura cuando el foco no está en un campo de texto.

### 9.1 Variante latina: el carácter manda

La variante latina no usa la posición física del teclado cirílico. La
interfaz busca el carácter que produce el teclado del PC en la tabla
`07B6h` y envía el código y el Shift que corresponden a ese carácter. Por
eso `1` escribe `1` y no `2`, aunque el código interno de la posición sea
`02h`; `Mayús+1` escribe `!`; `Mayús+4` escribe `$` (que el generador
cubano dibuja como `¤`); y AltGr se respeta, por ejemplo `@` en un teclado
español.

Ejemplos de la tabla latina:

| Carácter | Código | Shift | Byte de tabla |
|---|---:|---|---:|
| `1` | 2 | No | `31h` |
| `!` | 2 | Sí | `31h XOR 10h = 21h` |
| `2` | 12 | No | `32h` |
| `"` | 12 | Sí | `32h XOR 10h = 22h` |
| `q` | 9 | No | `71h` |
| `Q` | 9 | Sí | `71h XOR 20h = 51h` |
| `a` | 10 | No | `61h` |
| `A` | 10 | Sí | `61h XOR 20h = 41h` |
| `-` | 48 | No | `2Dh` |
| `=` | 48 | Sí | `2Dh XOR 10h = 3Dh` |
| `;` | 46 | No | `3Bh` |
| `+` | 46 | Sí | `3Bh XOR 10h = 2Bh` |
| `[` | 53 | Sí | `7Bh XOR 20h = 5Bh` |
| `@` | 49 | Sí | `60h XOR 20h = 40h` |
| `\` | 51 | Sí | `7Ch XOR 20h = 5Ch` |
| `_` | 55 | No | `5Fh` (sin Shift por caso especial) |

La tabla latina completa está en `07B6h`; el mapa carácter → `{código,
shift}` se construye al arrancar y cubre los 95 caracteres imprimibles del
ASCII. `herramientas/probar_teclado.js` recorre esos 95 caracteres y
comprueba que todos salen por la UART con el byte correcto.

El teclado virtual muestra siempre los rótulos fotografiados —cirílico
arriba y latino/símbolo abajo—, no la tabla latina. Desde la versión web
`_2`, al escribir con el teclado del PC en latino el emulador busca el
carácter en el mapa de rótulos, ilumina la tecla virtual que lo lleva y
envía el código y el Shift de la tabla `07B6h` que lo producen; al pulsar
una tecla virtual se emite su carácter impreso. Los caracteres sin rótulo,
como `'`, usan la posición de la tabla como respaldo. La variante solo
cambia la tabla del BIOS y el mapeo de las teclas, no la serigrafía.

### 9.2 Variante cirílica: la posición manda

En cirílico se conserva la asignación posicional de las fotos, que es la
que usa la tabla `077Ah`. La correspondencia del teclado del PC con los
códigos de la matriz es:

| Tecla del PC | Código | Nota |
|---|---:|---|
| `Q W E R T Y U I O P` | 11, 18, 25, 30, 31, 14, 17, 27, 34, 26 | Posición física de `Я В Е Р Т Ы У И О П` |
| `A S D F G H J K L` | 22, 19, 42, 10, 33, 49, 9, 21, 38 | Posición física de `А С Д Ф Г Х Й К Л` |
| `Z X C V B N M` | 45, 35, 13, 46, 39, 29, 23 | Posición física de `З Ь Ц Ж Б Н М` |
| Dígitos `1-0` | 12, 16, 20, 24, 28, 32, 36, 40, 44, 48 | La tabla cirílica decide el carácter |
| `-` / `=` | 52 | Tecla `- =` |
| `[` / `]` | 37, 41 | `Ш/[`, `Щ/]` |
| `;` / `'` | 2, 53 | `; +`, `: *` |
| `,` / `.` / `/` | 47, 54, 51 | `, <`, `. >`, `/ ?` |
| `\` | 50 | `Э/\` |
| `Espacio` | 7 | |
| `Esc`, `Tab`, `BackSpace`, `Return`, `Delete` | 0, 1, 56, 58, 59 | |
| Flechas | 60-63 | `ESC A/B/D/C` |
| `F1`, `F2`, `F3` | 4, 5, 6 | PF1-PF3 |
| `Print` / `Insert` | 8 | COPY / Print Screen |
| `Prior` / `Next` | 3 | SCR |
| `Shift`, `Ctrl` | — | Modificadores D6/D7 |
| Botón "Bloq Mayus" | — | Caps Lock del terminal |

### 9.3 Eco del host (loopback)

El terminal real es una terminal tonta: al pulsar una tecla, el BIOS
envía el carácter a la UART, pero **no lo dibuja**. El carácter aparece
en pantalla solo cuando la computadora host lo devuelve. Para que el
emulador se pueda usar sin conectar un host, la casilla **“Eco local
(host)”** viene **activada por defecto**:

* cada byte que el terminal transmite por la UART se reinyecta como si
  lo hubiera devuelto el host;
* los imprimibles se dibujan tal cual;
* `CR` se convierte en `CR + LF` para que el cursor baje de línea;
* `BS` se convierte en `BS + espacio + BS` para borrar el carácter
  anterior;
* `TAB` y `LF` se devuelven sin cambios;
* las flechas (`ESC A/B/C/D`) se devuelven para que el cursor se mueva;
* `ESC P/Q/R` (PF1-PF3) y la respuesta de identificación
  `ESC / K` / `ESC / L` **no** se devuelven, para no realimentar
  comandos;
* los demás caracteres de control no se ecoan.

La casilla está en el panel lateral, pestaña **Host**. Al desactivarla, el
comportamiento vuelve a ser el de la terminal real: el texto tecleado solo
aparece en el registro **UART TX** y en pantalla hay que enviarlo desde el
campo de envío del host. El registro **UART RX (host → terminal)** muestra
todo lo que entra en la terminal, incluido el eco.

Este eco es una comodidad del emulador, **no una función del BIOS**. El
modo local real del firmware se activa con `DLE` (`10h`) desde el host:
desvía los caracteres recibidos al puerto `7Bh` y el `LF` lo desactiva.
No es un eco: no devuelve nada al terminal ni dibuja en la VRAM. Los
detalles están en `06_comandos_y_protocolos.md`.

### 9.4 Variantes

La variante del emulador cambia a la vez la fuente y la tabla de teclado,
igual que el strap `6Eh` bit 3 del hardware. En la variante cirílica, las
teclas producen las letras cirílicas de la tabla `077Ah`; en la latina,
las de la tabla `07B6h`. El emulador web arranca en latino a 60 Hz; la
variante cirílica, la de las fotos, usa 50 Hz. El teclado virtual conserva
siempre los rótulos fotografiados: al cambiar de variante no se redibujan
las leyendas, solo cambian la tabla del BIOS y el mapeo de las teclas.

Los modificadores del teclado virtual se hunden y se tiñen de ámbar mientras
están activos. Ctrl y Shift lo hacen mientras se mantienen retenidos, tanto
desde el teclado físico como desde el virtual; Lock conserva ese aspecto
mientras el bloqueo está puesto y da un pulso al conmutar.

---

## 10. Resumen de certeza

| Elemento | Certeza |
|---|---|
| 8279 en `74h/75h` | Confirmado por el código |
| Secuencia `02h,34h,40h,E0h` | Confirmado; semántica de cada byte probable |
| Código de 6 bits + D6/D7 | Confirmado |
| Tabla latina en `07B6h` (64 bytes) | Confirmado |
| Tabla cirílica en `077Ah` (60 bytes) | Confirmado |
| Selección por `6Eh` bit 3 | Confirmado |
| Shift: XOR 10h / XOR 20h, `0` exceptuado | Confirmado |
| Ctrl: `AND 1Fh` | Confirmado |
| Caps Lock activo en bajo y prioritario sobre Shift | Confirmado |
| Código 3 = SCR, código 8 = COPY | Confirmado |
| Códigos 4-6 = PF1-PF3 = `ESC P/Q/R` | Muy probable (física); confirmado (código) |
| PF1-PF3 (`ESC P/Q/R`) sin efecto | Confirmado por el parser |
| Modo página: `ESC [` on, `ESC \` off; sin tecla | Confirmado |
| Identificación solo con `ESC Z` desde el host | Confirmado |
| Códigos 60-63 = flechas `ESC A/B/D/C` | Confirmado |
| `SPECIAL_SEND` usa siempre la tabla latina | Confirmado |
| La tabla cirílica coincide con el teclado fotografiado | Muy probable: 32 letras y dígitos coinciden; `—` y `⇤` no concuerdan con su rótulo |
| La tabla latina es un teclado QWERTY distinto | Muy probable |
| 68 teclas visibles = 64 exploradas + 4 modificadores | Confirmado por las fotos y el recuento |
| 18 posiciones de expansión vacías en este ejemplar | Confirmado por las fotos |
| La variante completa existió en la familia | Confirmado por las fotos (7221/7300) |
| La variante completa del 7205 usa otro firmware/controlador | Hipótesis |
| La 7221 usa un teclado con Intel 8748 | Muy probable (información histórica) |
| Tecla física del código 55 (`Ъ`/`_`) | Probable: rotulada `—`, asignada por eliminación |
| Tecla física del código 57 (LF) | Hipótesis: rotulada `⇤`, asignada por eliminación |
| Conector 2×17 o 2×20 | Probable, sin medir |
