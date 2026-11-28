# 04 — Video y caracteres

Este documento describe la cadena de video del CID-7205 / SM-7213: el
controlador 8275, la temporización, la celda de carácter, el generador
`2716_G.BIN` y el modo gráfico. Las conclusiones se basan en el BIOS
`2716_95.BIN`, en el volcado del generador y en las hojas de datos del
8275 conservadas en el proyecto.

---

## 1. Resumen

| Elemento | Valor | Certeza |
|---|---|---|
| Controlador | Intel 8275 o clon KR580VG75 | Muy probable |
| Formato | 80 columnas × 24 filas | Confirmado |
| Celda | 8×10 (60 Hz) u 8×12 (50 Hz) | Confirmado por el BIOS |
| Glifo | 8×8, área activa 5×7 | Confirmado por el volcado |
| Resolución activa | 640×240 (60 Hz) o 640×288 (50 Hz) | Confirmado por la temporización |
| Resolución entrelazada | 640×480 o 640×576 | Modelo del emulador |
| Generador | 2716 de 2 KB, dos bancos de 1 KB | Confirmado |
| Bancos | 0 = latino/ASCII, 1 = cirílico KOI-7 N2 | Confirmado |
| Selección de banco | Strap `6Eh` bit 3 (8255 PC3) | Confirmado por el código |
| Cursor | Bloque a video inverso, parpadeante, del 8275 | Confirmado |
| Color | Sin atributos por carácter en este BIOS | Confirmado por el código |

---

## 2. Programación del 8275

El 8275 se direcciona por `3Ch` (datos/parámetros) y `3Dh` (comando y
estado). La secuencia de arranque del BIOS es:

```
OUT (3Dh), 00h          ; comando de reset / carga de parámetros
OUT (3Ch), 4Fh          ; parámetro 1
OUT (3Ch), 57h          ; parámetro 2
OUT (3Ch), 79h o 7Bh    ; parámetro 3 (10 o 12 líneas)
OUT (3Ch), 4Ah          ; parámetro 4
OUT (3Dh), E0h          ; Preset Counters
OUT (3Dh), 23h          ; Start Display
```

El cursor se fija con:

```
OUT (3Dh), 80h
OUT (3Ch), columna      ; 0-79
OUT (3Ch), fila         ; 0-23
```

### 2.1 Parámetro 1: `4Fh`

```
4Fh = 0100 1111b
      ││││ ││││
      ││││ └┴┴┴─ HHHHHHH = 79  → 80 caracteres por fila
      │└┴┴──────── (bits 6-0)
      └─────────── S = 0: filas normales (no espaciadas)
```

### 2.2 Parámetro 2: `57h`

```
57h = 0101 0111b
      ││││ ││││
      ││││ └┴┴┴─ RRRRRR = 23 → 24 filas de caracteres
      │└┴┴─────── VV = 01    → 2 filas de retrazo vertical
      └─────────── (bits 7-6)
```

### 2.3 Parámetro 3: `79h` / `7Bh`

```
79h = 0111 1001b       7Bh = 0111 1011b
      ││││ ││││              ││││ ││││
      ││││ └┴┴┴─ LLLL = 9   └┴┴┴─ LLLL = 11
      ││││        → 10 líneas     → 12 líneas
      └┴┴┴─────── UUUU = 7  → subrayado en la línea 7
```

El BIOS elige `79h` para la variante latina (60 Hz) y `7Bh` para la
cirílica (50 Hz). Es el mismo strap `6Eh` bit 3 que selecciona la fuente y
la tabla de teclado.

### 2.4 Parámetro 4: `4Ah`

```
4Ah = 0100 1010b
      ││││ ││││
      ││││ └┴┴┴─ ZZZZ = 10 → 22 cuentas de retrazo horizontal
      ││└┴─────── CC = 00   → cursor de bloque a video inverso, parpadeante
      │└───────── F = 1     → atributos de campo no transparentes
      └────────── M = 0     → contador de línea en modo 0 (sin offset)
```

La combinación `F = 1` es importante: en modo no transparente, los códigos
de atributo de campo no se interpretan como tales y los códigos `00h-1Fh`
pueden mostrarse como glifos. Es coherente con el uso de pseudográficos en
la VRAM y con el hecho de que el BIOS nunca escribe atributos.

---

## 3. Temporización

| Parámetro | 60 Hz (latino) | 50 Hz (cirílico) |
|---|---:|---:|
| Caracteres por fila | 80 | 80 |
| Retrazo horizontal | 10 caracteres | 10 caracteres |
| Total de caracteres por línea | 90 | 90 |
| Filas de caracteres | 24 | 24 |
| Líneas por fila | 10 | 12 |
| Filas de retrazo vertical | 2 | 2 |
| Líneas totales | 260 | 312 |
| Frecuencia de línea | 15,6 kHz | 15,6 kHz |
| Frecuencia de cuadro | 60 Hz | 50 Hz |
| Reloj de carácter | 1,404 MHz | 1,404 MHz |
| Reloj de punto (×8) | 11,232 MHz | 11,232 MHz |
| Resolución activa | 640×240 | 640×288 |

La relación es exacta:

```
90 caracteres/línea × 260 líneas × 60 Hz = 1.404.000 caracteres/s
90 caracteres/línea × 312 líneas × 50 Hz = 1.404.000 caracteres/s
1.404.000 × 8 = 11.232.000 puntos/s
```

### 3.1 La ambigüedad del HRTC

El parámetro `4Ah` tiene `ZZZZ = 10`. La tabla de la hoja de datos del 8275
dice que el número de cuentas de retrazo es `2 × (ZZZZ + 1)`, es decir, 22
cuentas. Si cada cuenta equivale a un carácter, la línea tendría
`80 + 22 = 102` caracteres y el reloj de punto sería
`102 × 8 × 15.600 = 12,73 MHz`, no 11,232 MHz.

El modelo actual del emulador usa **90 caracteres por línea** (80 + 10) y
11,232 MHz, que es la hipótesis coherente con los relojes de la familia y
con el resto de la documentación. La diferencia puede explicarse por:

1. una errata o una lectura incompleta de la tabla del datasheet;
2. una cuenta de retrazo que no equivale a un carácter completo;
3. un reloj de punto distinto en esta revisión del hardware.

**Estado:** pendiente de medir con un osciloscopio o con la placa real. Por
ahora se mantiene el modelo de 90 caracteres y se documentan ambas
posibilidades.

### 3.2 Entrelazado

El CRT barre dos campos por cuadro. El emulador no modela los dos campos
por separado: dibuja la trama activa y **duplica cada línea verticalmente**
para representar el entrelazado. El resultado es:

| Variante | Trama activa | Imagen entrelazada | Cuadro |
|---|---:|---:|---:|
| Latina | 640×240 | 640×480 | 60 Hz |
| Cirílica | 640×288 | 640×576 | 50 Hz |

La duplicación conserva la relación de aspecto 4:3 del monitor y hace que
el texto se vea con la separación vertical típica de un CRT entrelazado.
En la ventana del emulador la imagen se estira al área disponible; en las
capturas PNG se guarda a 640×480 o 640×576.

![Cadena de video y temporización](fotos/mapa_video_CM7213.png)

*Figura 1. De la VRAM al 8275, el generador de caracteres y la salida de
video. La tabla inferior resume la temporización de las dos variantes.*

---

## 4. Celda, glifo y cursor

La celda es de 8 píxeles de ancho por 10 o 12 líneas de alto. El glifo
ocupa las 8 primeras líneas; las 2 o 4 restantes son separación vertical.
El área activa de los caracteres alfanuméricos es de 5×7, con una columna
y una fila de separación.

```
celda 8×10 (latina)          celda 8×12 (cirílica)
┌────────┐                   ┌────────┐
│ glifo  │ 8 líneas          │ glifo  │ 8 líneas
│ 8×8    │                   │ 8×8    │
├────────┤                   ├────────┤
│ blanco │ 2 líneas          │ blanco │ 4 líneas
└────────┘                   └────────┘
```

El 8275 entrega `LC0-LC3` (4 bits de línea). El generador usa solo
`LC0-LC2` (8 líneas). `LC3` se usa con lógica externa para blanquear las
líneas 8-11; no selecciona el banco. El subrayado del 8275 está en la
línea 7 (`UUUU = 7`), que coincide con la última línea del glifo.

El cursor es un bloque de hardware del 8275 (`CC = 00`): video inverso,
parpadeante, generado por el propio controlador. No es un glifo del
generador y no ocupa un código de la VRAM. La posición se envía con el
comando `80h` y dos bytes (columna, fila).

---

## 5. El generador de caracteres

`2716_G.BIN` es una EPROM de 2048 bytes organizada como:

```
2 bancos × 128 glifos × 8 bytes = 2048 bytes
```

La dirección de la EPROM se forma así:

| Línea de dirección | Fuente | Función |
|---|---|---|
| `A0-A2` | `LC0-LC2` del 8275 | Fila 0-7 del glifo |
| `A3-A9` | `D0-D6` del código de carácter | 128 glifos por banco |
| `A10` | Strap `6Eh` bit 3 (8255 PC3) | Banco 0 / banco 1 |

El 8275 no selecciona el banco: el strap es global para toda la pantalla.
Por eso el hardware real muestra **un solo banco a la vez**. La vista de
demostración del emulador que muestra los dos bancos en filas distintas es
una licencia didáctica, no una pantalla posible en el hardware.

![Banco 0: latino/ASCII](fotos/chargen_bank0_latin.png)

![Banco 1: cirílico KOI-7 N2](fotos/chargen_bank1_cyrillic.png)

---

## 6. Banco 0: latino/ASCII

El banco 0 sigue el ASCII imprimible con dos particularidades:

* el código `24h` no es `$` sino el signo monetario **`¤`**, que coincide
  con la leyenda `4 ¤` de la tecla del 4;
* el código `7Fh` es un **glifo de caja/relleno**, no el carácter de
  control DEL.

| Rango | Contenido |
|---|---|
| `00h-1Fh` | Pseudográficos compartidos con el banco 1 |
| `20h-7Eh` | ASCII imprimible, con `24h = ¤` |
| `7Fh` | Caja/relleno |

Los pseudográficos `00h-1Fh` incluyen un diamante, un bloque sólido,
flechas, líneas horizontales, dígitos pequeños y signos de puntuación.
Son los mismos en ambos bancos y se usan en el modo gráfico. La hoja
`chargen_bank0_latin.png` permite verlos uno por uno.

---

## 7. Banco 1: cirílico KOI-7 N2

El banco 1 sigue el repertorio **KOI-7 N2** (GOST 13052-74), con las
particularidades que se indican abajo. Las minúsculas `60h-7Eh` son
correctas; las mayúsculas tienen dos glifos intercambiados y faltan dos
letras.

### 7.1 Mayúsculas `40h-5Fh`

| Código | KOI-7 N2 | Glifo real | Nota |
|---|---|---|---|
| `40h` | Ю | Ю | Correcto |
| `41h` | А | **Э** | Anomalía: falta А |
| `42h` | Б | **З** | Anomalía: falta Б |
| `43h` | Ц | Ц | Correcto |
| `44h` | Д | Д | Correcto |
| `45h` | Е | Е | Correcto |
| `46h` | Ф | Ф | Correcto |
| `47h` | Г | Г | Correcto |
| `48h` | Х | Х | Correcto |
| `49h` | И | И | Correcto |
| `4Ah` | Й | Й | Correcto |
| `4Bh` | К | К | Correcto |
| `4Ch` | Л | Л | Correcto |
| `4Dh` | М | М | Correcto |
| `4Eh` | Н | Н | Correcto |
| `4Fh` | О | О | Correcto |
| `50h` | П | П | Correcto |
| `51h` | Я | Я | Correcto |
| `52h` | Р | Р | Correcto |
| `53h` | С | С | Correcto |
| `54h` | Т | Т | Correcto |
| `55h` | У | У | Correcto |
| `56h` | Ж | Ж | Correcto |
| `57h` | В | В | Correcto |
| `58h` | Ь | Ь | Correcto |
| `59h` | Ы | Ы | Correcto |
| `5Ah` | З | З | Correcto, pero duplica el `42h` |
| `5Bh` | Ш | Ш | Correcto |
| `5Ch` | Э | Э | Correcto, pero duplica el `41h` |
| `5Dh` | Щ | Щ | Correcto |
| `5Eh` | Ч | Ч | Correcto |
| `5Fh` | Ъ | Ъ | Correcto |

La anomalía es concreta: los códigos `41h` y `42h` contienen `Э` y `З` en
lugar de `А` y `Б`. Como `З` y `Э` ya existen en `5Ah` y `5Ch`, el
resultado es que **А y Б no están disponibles en mayúsculas**. Las
minúsculas `а` y `б` sí existen en `61h` y `62h`.

No se conoce la causa. Puede ser un error de copia del generador, una
adaptación deliberada a otro repertorio o una particularidad de la
variante cubana. Está **confirmado en el volcado** y se reproduce en el
emulador.

### 7.2 Minúsculas `60h-7Fh`

| Código | Glifo | Código | Glifo | Código | Glifo | Código | Glifo |
|---|---|---|---|---|---|---|---|
| `60h` | ю | `68h` | х | `70h` | п | `78h` | ь |
| `61h` | а | `69h` | и | `71h` | я | `79h` | ы |
| `62h` | б | `6Ah` | й | `72h` | р | `7Ah` | з |
| `63h` | ц | `6Bh` | к | `73h` | с | `7Bh` | ш |
| `64h` | д | `6Ch` | л | `74h` | т | `7Ch` | э |
| `65h` | е | `6Dh` | м | `75h` | у | `7Dh` | щ |
| `66h` | ф | `6Eh` | н | `76h` | ж | `7Eh` | ч |
| `67h` | г | `6Fh` | о | `77h` | в | `7Fh` | caja/relleno |

El código `7Fh` no es la `ъ` minúscula: es un glifo de caja/relleno. Por
eso la `ъ` minúscula no está disponible. La tecla `Ъ` envía `5Fh` y el
BIOS tiene un caso especial que no aplica Shift ni Caps Lock, así que
tampoco se puede llegar a `7Fh` desde esa tecla; `7Fh` solo entra desde
el host o como código de la tecla DEL.

### 7.3 Comparación con KOI-7 N2

| Aspecto | KOI-7 N2 estándar | `2716_G` banco 1 |
|---|---|---|
| Mayúsculas `40h-5Fh` | 32 letras | 30 letras + 2 duplicados |
| `41h` | А | Э |
| `42h` | Б | З |
| Minúsculas `60h-7Fh` | 32 letras | 31 letras + caja |
| `7Fh` | ъ | caja/relleno |

---

## 8. Modo gráfico

El modo gráfico se activa con `ESC F` y se desactiva con `ESC G` (en la
tabla efectiva; véase `06_comandos_y_protocolos.md`). El BIOS lo
implementa en `017Bh-0195h`:

```
Si GRAPH_MODE = 0:
    si código < 20h → ignorar (control)
    si código = 7Fh → ignorar
    si no → escribir el código tal cual
Si GRAPH_MODE ≠ 0:
    si código < 5Eh → escribir el código tal cual
    si código = 5Eh → escribir 20h (espacio)
    si código ≥ 5Fh → escribir código − 5Fh
    si código = 7Fh → ignorar (se comprueba antes)
```

La traducción queda:

| Código tecleado | Glifo escrito |
|---|---|
| `5Eh` | `20h` (espacio) |
| `5Fh` | `00h` |
| `60h-7Eh` | `01h-1Fh` |
| `7Fh` | ignorado |

Así, en modo gráfico los códigos `5Fh-7Eh` permiten dibujar los
pseudográficos `00h-1Fh` con el teclado. Es el mecanismo habitual de los
terminales de la época para dibujar líneas y cajas sin caracteres de
dibujo dedicados.

---

## 9. Cursor, atributos y color

* **Cursor:** bloque a video inverso, parpadeante, generado por el 8275.
  El BIOS lo mueve con el comando `80h`; este firmware no tiene un
  comando para ocultarlo.
* **Atributos:** el parámetro `4Ah` pone `F = 1` (atributos de campo no
  transparentes). El BIOS no escribe códigos de atributo; la VRAM solo
  contiene códigos `00h-7Fh`. Por eso los pseudográficos se ven como
  glifos y no como atributos.
* **Color:** el BIOS no genera atributos de color por carácter. El video
  puede ser compuesto o TTL RGB según el hardware; el color, si existe,
  es global o externo. La documentación histórica de la familia menciona
  7 colores, pero este firmware de 2 KB no los controla.

---

## 10. Entrelazado y emulación

El emulador `emu_cm7213.py` dibuja la trama activa y, si
`interlaced=True`, duplica cada línea verticalmente. La función
`screen_image()` devuelve:

| Variante | `cell_height` | Trama | Entrelazada |
|---|---:|---:|---:|
| Latina | 10 | 640×240 | 640×480 |
| Cirílica | 12 | 640×288 | 640×576 |

La GUI estira la imagen al `Canvas` de la izquierda y mantiene la relación
4:3. Las capturas `fotos/captura_pantalla.png`, `fotos/captura_conjuntos.png`
y `fotos/captura_intro.png` se generan con este modelo.

La limitación principal es que el emulador no modela el DMA del 8275 ni el
arbitraje del bus. Modela el contenido de la VRAM y la interrupción de
video, que es suficiente para que el BIOS real arranque y dibuje.

---

## 11. Resumen de certeza

| Elemento | Certeza |
|---|---|
| 80×24 caracteres | Confirmado |
| Celda 8×10 / 8×12 | Confirmado por los parámetros |
| Glifo 8×8, activo 5×7 | Confirmado por el volcado |
| 640×240 / 640×288 activos | Confirmado por la temporización |
| 640×480 / 640×576 entrelazados | Modelo del emulador |
| 1,404 MHz / 11,232 MHz | Muy probable |
| HRTC de 10 vs 22 cuentas | Pendiente (ver §3.1) |
| Dos bancos de 1 KB | Confirmado |
| Banco 0 = latino/ASCII | Confirmado |
| Banco 1 = KOI-7 N2 | Confirmado con anomalías |
| `24h = ¤` | Confirmado |
| `7Fh = caja` | Confirmado |
| `41h = Э`, `42h = З` | Confirmado; causa desconocida |
| Modo gráfico `5Eh-7Eh` | Confirmado por el código |
| Cursor de bloque del 8275 | Confirmado |
| Sin color por carácter | Confirmado por el BIOS |
