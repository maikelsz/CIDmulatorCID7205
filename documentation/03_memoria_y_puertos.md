# 03 — Memoria y puertos de E/S

Este documento describe el mapa de memoria, la organización de la RAM, la
tabla de punteros de fila, la VRAM y el mapa de puertos del BIOS
`2716_95.BIN`. Las direcciones son las que ve el Z80; no se ha medido el
plano físico de la placa, por lo que la decodificación exacta de los chips
se marca como **muy probable** cuando no se deduce del código.

---

## 1. Mapa de memoria

| Rango | Tamaño | Uso | Certeza |
|---|---:|---|---|
| `0000h-07FFh` | 2 KB | BIOS en la EPROM `2716_95.BIN` | Confirmado |
| `0800h-0FFFh` | 2 KB | No usado por este BIOS; posible expansión | Muy probable |
| `1000h-17FFh` | 2 KB | RAM: variables, buffer de teclado, pila y VRAM | Confirmado |
| `1800h-FFFFh` | — | No usado / no decodificado | Muy probable |

La ROM se selecciona con `A11 = 0` y la RAM con `A12 = 1`, `A11 = 0`
(`1000h-17FFh`). El BIOS no contiene ningún acceso por encima de `17FFh`.
La decodificación física exacta (por ejemplo, con una GAL o lógica
discreta) no está confirmada, pero el mapa es coherente con un diseño de
2 KB de ROM + 2 KB de RAM.

```
0000h ┌──────────────────────────────┐
      │ BIOS 2716_95 (2 KB)          │
07FFh ├──────────────────────────────┤
0800h │ no usado / expansión         │
0FFFh ├──────────────────────────────┤
1000h │ variables y punteros (128 B) │
107Fh ├──────────────────────────────┤
1080h │ VRAM 24 x 80 = 1920 B        │
17FFh └──────────────────────────────┘
```

![Mapa de memoria de la CID-7205 / SM-7213](fotos/mapa_memoria_CM7213.png)

*Figura 1. Mapa general y detalle de la RAM baja. El detalle no está a
escala: la VRAM ocupa 1920 de los 2048 bytes de RAM.*

---

## 2. Organización de la RAM

La RAM tiene 2048 bytes. El BIOS la divide así:

| Rango | Bytes | Contenido |
|---|---:|---|
| `1000h-1017h` | 24 | Tabla de punteros de fila (una entrada por fila) |
| `1018h` | 1 | No usado |
| `1019h` | 1 | `VID_ROW_IDX`: índice de fila para la IRQ de video |
| `101Ah` | 1 | `XOFF_SENT`: indica que se envió XOFF |
| `101Bh-101Ch` | 2 | `KB_WR_PTR`: puntero de escritura del buffer de teclado |
| `101Dh-101Eh` | 2 | `KB_RD_PTR`: puntero de lectura del buffer de teclado |
| `101Fh` | 1 | `UART_HIGHBIT`: strap de bit 7 de la UART |
| `1020h` | 1 | `CURSOR_ROW`: fila lógica del cursor (0-23) |
| `1021h` | 1 | `CURSOR_COL`: columna lógica del cursor (0-79) |
| `1022h` | 1 | `SCROLL_PENDING`: scroll pendiente |
| `1023h` | 1 | `ESC_PENDING`: secuencia ESC en curso |
| `1024h` | 1 | `CURSOR_TMP`: fila/columna temporal |
| `1025h` | 1 | `PAGE_MODE`: modo página |
| `1026h` | 1 | `KEY_LATCH`: segunda tecla o código pendiente |
| `1027h` | 1 | `PRINT_FLAG`: impresión en curso |
| `1028h` | 1 | `ROW_DIRTY`: fila sucia |
| `1029h` | 1 | `XOFF_RCVD`: XOFF recibido del host |
| `102Ah` | 1 | `AUX_MODE`: modo auxiliar |
| `102Bh` | 1 | `AUTO_PRINT`: impresión automática |
| `102Ch` | 1 | No usado |
| `102Dh` | 1 | `PRINT_TARGET`: destino de impresión |
| `102Eh` | 1 | `GRAPH_MODE`: modo gráfico |
| `102Fh` | 1 | `LOCAL_MODE`: modo local |
| `1030h` | 1 | `BLINK_TIMER`: contador de parpadeo |
| `1031h` | 1 | `BLINK_ENABLE`: habilitación de parpadeo |
| `1032h` | 1 | `PRINT_SCREEN_REQ`: solicitud de print screen |
| `1033h` | 1 | `KB_COUNT`: caracteres en el buffer de teclado |
| `1034h-1066h` | 51 | `KB_BUF`: buffer circular de teclado |
| `1067h-107Fh` | 25 | Zona libre; la pila crece hacia abajo desde `1080h` |
| `1080h-17FFh` | 1920 | VRAM: 24 filas × 80 columnas |

La pila del sistema se fija en `SP = 1080h` y crece hacia direcciones
menores. Por eso los primeros bytes de la VRAM (`1080h` hacia abajo) no
deben usarse como datos permanentes: las interrupciones y las llamadas
empujan allí. El área `1067h-107Fh` queda como colchón entre el buffer de
teclado y la pila.

### 2.1 La tabla de punteros de fila

La pantalla no se direcciona de forma lineal con una fórmula fija. El BIOS
mantiene en `1000h-1017h` una tabla de 24 punteros, uno por fila:

```
dirección_de_fila = 1000h + ((puntero & 7Fh) << 4)
```

* Los **7 bits bajos** codifican la dirección en unidades de 16 bytes.
  Por eso una fila de 80 bytes ocupa 5 unidades de 16 bytes (`80 = 5 × 16`).
* El **bit 7** es el indicador de **fila sucia** (`1` = pendiente de
  borrar/rellenar por la IRQ de video).
* En el arranque, los punteros son `88h, 8Dh, 92h, ...` (suman `5` por
  fila). La fila 0 queda en `1000h + (08h << 4) = 1080h`; la fila 23 en
  `17B0h`. La última fila termina justo en `1800h`.

Esta indirección permite **reubicar filas** sin mover los 80 bytes: para
hacer scroll basta con cambiar los punteros. Es la base de las dos
regiones de trabajo y de la página que mencionan los catálogos, aunque el
BIOS de 2 KB solo implementa una pantalla y un scroll.

### 2.2 La VRAM

La VRAM ocupa `1080h-17FFh` (1920 bytes) y contiene **códigos de
carácter**, no píxeles. Cada celda es un byte:

* bits `D0-D6`: código de carácter (0-127);
* bit `D7`: no se usa para el glifo; el BIOS lo enmascara con `7Fh`.

El 8275 lee la VRAM por DMA y la usa para direccionar el generador de
caracteres. El Z80 escribe en la VRAM durante el retrazo o mediante la
lógica de filas sucias. El emulador no modela el arbitraje ciclo a ciclo:
modela el efecto observable (el contenido de la VRAM y la IRQ de video).

### 2.3 El relleno de fila por pila

La rutina de video no limpia la fila con un bucle de escritura normal.
Carga `SP` con la dirección del final de la fila y usa `PUSH` para escribir
espacios (`20h`) hacia abajo, aprovechando la pila como puntero y como
almacén temporal. Después restaura `SP`. Es una optimización de tamaño y
velocidad típica de un BIOS de 2 KB, pero también una fuente de
fragilidad: si la fila no está bien alineada o el puntero es incorrecto,
la pila puede escribir fuera de la VRAM.

---

## 3. Mapa de puertos

| Puerto | Chip | Dirección | Uso |
|---:|---|---|---|
| `3Ch` | 8275 | escritura | Datos/parámetros del CRTC |
| `3Dh` | 8275 | escritura/lectura | Comando y estado del CRTC |
| `5Ch` | 8251 | lectura/escritura | Datos de la UART (RX/TX) |
| `5Dh` | 8251 | lectura/escritura | Control/estado de la UART |
| `6Ch` | 8255 | lectura | Puerto A: estado del terminal |
| `6Dh` | 8255 | escritura/lectura | Puerto B: datos a la impresora |
| `6Eh` | 8255 | lectura/escritura | Puerto C: handshake del grupo B, strap de variante y salidas |
| `6Fh` | 8255 | escritura | Control del 8255 (modo y BSR) |
| `74h` | 8279 | lectura | Datos/FIFO del teclado |
| `75h` | 8279 | lectura/escritura | Estado/comando del teclado |
| `7Bh` | — | escritura | Salida local/auxiliar (función exacta sin confirmar) |

Los puertos `3Ch/3Dh`, `5Ch/5Dh`, `74h/75h` y `6Ch-6Fh` son los mapas
clásicos de los chips de la familia. La coincidencia con el código es
muy fuerte; la única duda es la decodificación física exacta y el uso de
`7Bh`.

---

## 4. El 8255 / KR580VV55A

El BIOS escribe cuatro puertos consecutivos `6Ch-6Fh`, el mapa clásico del
8255: PA, PB, PC y control. La secuencia de inicialización es:

```
OUT (6Fh), 95h    ; palabra de modo
OUT (6Fh), 03h    ; BSR: set PC1
OUT (6Fh), 0Dh    ; BSR: set PC6
OUT (6Fh), 05h    ; BSR: set PC2 (INTE B)
```

y más tarde:

```
OUT (6Fh), 09h    ; BSR: set PC4
OUT (6Fh), 08h    ; BSR: reset PC4
OUT (6Fh), 0Fh    ; BSR: set PC7
```

### 4.1 Palabra de modo `95h`

```
95h = 1001 0101b
      ││││ ││││
      ││││ │││└─ D0 = 1: PC0-PC3 entrada (PC3 = strap; PC0-PC2 = handshake en modo 1)
      ││││ ││└── D1 = 0: PB salida
      ││││ │└─── D2 = 1: grupo B modo 1
      ││││ └──── D3 = 0: PC4-PC7 salida
      │││└────── D4 = 1: PA entrada
      ││└─────── D5 = 0
      │└──────── D6 = 0  → grupo A modo 0
      └───────── D7 = 1: modo set
```

| Grupo | Modo | Puerto A/B | Puerto C |
|---|---|---|---|
| A | 0 | PA entrada | PC4-PC7 salida |
| B | 1 | PB salida | PC0-PC2 handshake, PC3 entrada |

La diferencia con una lectura apresurada es importante: **no** es un 8255
en modo 0 por ambos grupos. El grupo B está en modo 1 (*strobed output*),
lo que da a PC0-PC2 su función de handshake y convierte PC2 en `INTR`.

![Interfaz 8255 de la CID-7205 / SM-7213](fotos/interfaz_8255_CM7213.png)

*Figura 2. Reparto de los puertos A, B y C del 8255. La función física de
PC4, PC6 y PC7 no se deduce del firmware.*

### 4.2 Puerto A (`6Ch`): estado

| Bit | Señal | Polaridad / uso |
|---:|---|---|
| 7 | IRQ de video | 1 = hay interrupción de video pendiente |
| 6 | IRQ de UART | 1 = dato recibido |
| 5 | IRQ de teclado | 1 = tecla disponible |
| 4 | No usado | — |
| 3 | Strap UART bit 7 | 1 = dejar bit 7 limpio; 0 = forzar marca |
| 2 | Caps Lock | Activo en bajo: 0 = Caps Lock ON |
| 1 | Listo local | Activo en bajo: 0 = listo |
| 0 | Strap UART 8 bits | 1 = 8 bits; 0 = 7 bits |

Los bits 0 y 3 seleccionan el modo de la UART en el arranque. Los bits 2
y 1 son entradas de straps/interruptores. Los bits 5-7 son las tres
fuentes de interrupción que el BIOS consulta en `RST 38h`.

### 4.3 Puerto B (`6Dh`): impresora

El BIOS escribe el byte de datos en `6Dh`. Antes de escribir, `PRN_OUT`
espera a que `6Eh` bit 0 sea 1. En modo 1 ese bit es `/OBF`: 1 significa
que no hay un byte pendiente y que la impresora puede aceptar el
siguiente. `PRN_READY` hace una pequeña espera, escribe `00h` en `6Dh`
como sonda y lee `6Eh`; si `/OBF` está a 1 devuelve carry (lista). Si no,
ejecuta el BSR `05h`, que en modo 1 pone el flip-flop **INTE B**
(habilitación de la interrupción de la impresora), y vuelve sin carry. El
firmware no instala un manejador de esa interrupción: el efecto práctico
es que la operación se aborta.

### 4.4 Puerto C (`6Eh`): handshake y strap

| Bit | Dirección | Función en modo 1 | Uso en el BIOS |
|---:|---|---|---|
| 0 | salida | `/OBF` (activo en bajo) | 1 = impresora lista |
| 1 | entrada | `/ACK` (activo en bajo) | No consultado |
| 2 | salida | `INTR`; el BSR controla `INTE B` | BSR `05h` habilita INTE B |
| 3 | entrada | PC3 | Strap de variante: 0 = latino/60 Hz, 1 = cirílico/50 Hz |
| 4 | salida | PC4 | BSR `09h`/`08h` durante el relleno de video |
| 5 | salida | PC5 | No usado |
| 6 | salida | PC6 | BSR `0Dh` en la inicialización; función física no confirmada |
| 7 | salida | PC7 | BSR `0Fh` en la campana y en el error de RAM; el temporizador lo alterna con `XOR 80h` sobre `6Eh` |

La función física de PC4, PC6 y PC7 no se deduce del firmware. PC4 se pone
a 1 antes del relleno de una fila de VRAM y a 0 al terminar; PC7 se pone a
1 en la campana y en el error de RAM, y el temporizador lo alterna.
Podrían ser señales de vídeo, de un altavoz o de indicadores, pero **no
hay evidencia en la ROM de que controlen los LEDs del panel**. La
asignación de los LEDs `ALARM` y `ENLACE` queda como no confirmada.

### 4.5 Comandos BSR

El formato BSR estándar del 8255 es `D7=0`, `D6-D4=0`, `D3-D1` = número de
pin (0-7) y `D0` = 1 para poner, 0 para limpiar.

| Comando | Binario | Pin | Efecto | Uso en el BIOS |
|---:|---|---:|---|---|
| `03h` | 0000 0011 | PC1 | Set PC1 | Inicialización |
| `0Dh` | 0000 1101 | PC6 | Set PC6 | Inicialización |
| `05h` | 0000 0101 | PC2 | Set PC2 / INTE B | Impresora no lista |
| `09h` | 0000 1001 | PC4 | Set PC4 | Relleno de video |
| `08h` | 0000 1000 | PC4 | Reset PC4 | Fin del relleno de video |
| `0Fh` | 0000 1111 | PC7 | Set PC7 | Campana / error de RAM |

En modo 1, el BSR sobre PC2 no escribe el pin `INTR` (que es una salida
del handshake) sino el flip-flop `INTE B`. Los demás comandos sí actúan
sobre el latch de salida de PC.

> **Nota sobre el nombre `VID_CTRL`.** El listado llama `VID_CTRL` al
> puerto `6Fh`, pero es el registro de control del 8255, no un chip de
> vídeo independiente. Los valores `09h`, `08h`, `0Fh`, `03h`, `0Dh` y
> `05h` son comandos BSR, no datos de vídeo.

---

## 5. El 8275 / KR580VG75

El 8275 se programa por `3Dh` (comando/estado) y `3Ch` (datos). La
secuencia de arranque es:

```
OUT (3Dh), 00h          ; Reset / comando de parámetros
OUT (3Ch), 4Fh          ; 80 caracteres por fila
OUT (3Ch), 57h          ; 24 filas + 2 filas de retrazo vertical
OUT (3Ch), 79h o 7Bh    ; 10 o 12 líneas por fila, subrayado en 7
OUT (3Ch), 4Ah          ; modo, atributos, cursor y retrazo horizontal
OUT (3Dh), E0h          ; Preset Counters
OUT (3Dh), 23h          ; Start Display
```

El cursor se fija con:

```
OUT (3Dh), 80h
OUT (3Ch), columna
OUT (3Ch), fila
```

El parámetro `79h/7Bh` se selecciona con el bit 3 de `6Eh`: `79h` para
latino (10 líneas) y `7Bh` para cirílico (12 líneas). Es el mismo strap
que selecciona la fuente y la tabla de teclado.

En `04_video_y_caracteres.md` se decodifican los cuatro parámetros y la
temporización.

---

## 6. El 8279 / KR580VV79

El 8279 se usa solo como controlador de teclado; la sección de display de
7 segmentos no se emplea. La inicialización escribe en `75h`:

```
02h, 34h, 40h, E0h
```

La decodificación **probable** es:

| Byte | Significado probable |
|---:|---|
| `02h` | Modo de entrada / scan |
| `34h` | Divisor de reloj (20) |
| `40h` | Lectura de FIFO |
| `E0h` | Fin de interrupción / habilitación (semántica exacta sin confirmar) |

El estado se lee en `75h`; los tres bits bajos indican cuántas teclas hay
en la FIFO. El dato se lee en `74h` con este formato:

| Bits | Contenido |
|---:|---|
| `D5-D0` | Código de tecla (0-63) |
| `D6` | Shift |
| `D7` | Ctrl |

El 8279 puede escanear hasta 8×8 = 64 teclas. La tabla del BIOS define
exactamente 64 códigos, lo que coincide con el bloque principal del
teclado. Las 18 posiciones de expansión de la placa no están pobladas y
no tienen código en esta ROM.

---

## 7. El 8251 / KR580VV51

El 8251 se programa por `5Dh` (control/estado) y `5Ch` (datos). El modo
depende de los straps leídos en `6Ch`:

| Strap bit 0 | Strap bit 3 | Modo | Palabra |
|---:|---:|---|---:|
| 1 | — | 8N1 | `4Eh` |
| 0 | 0 | 7E1 | `5Ah` |
| 0 | 1 | 7O1 | `7Ah` |

Después escribe `17h` (habilitar TX/RX, limpiar errores). El bit 3 del
strap también controla si el bit 7 de los caracteres transmitidos se deja
como está o se fuerza a marca. En la práctica, el BIOS usa 7 bits para la
variante cirílica y 8 bits para la latina.

El estado de la UART se lee en `5Dh`:

| Bit | Señal |
|---:|---|
| 0 | TxRDY |
| 1 | RxRDY |
| 4 | Overrun |
| 5 | Framing error |

El BIOS no usa un 8251 con FIFO; cada byte recibido genera una
interrupción y se copia al buffer circular de teclado.

---

## 8. Resumen de certeza

| Elemento | Certeza |
|---|---|
| ROM en `0000h-07FFh` | Confirmado |
| RAM en `1000h-17FFh` | Confirmado |
| VRAM en `1080h-17FFh` | Confirmado |
| Tabla de punteros en `1000h-1017h` | Confirmado |
| 8275 en `3Ch/3Dh` | Confirmado por la secuencia |
| 8251 en `5Ch/5Dh` | Confirmado por la secuencia |
| 8255 en `6Ch-6Fh` | Confirmado por la secuencia |
| 8279 en `74h/75h` | Confirmado por la secuencia |
| 8255 `95h` = grupo A modo 0 / grupo B modo 1 | Confirmado por el datasheet |
| Asignación de PC4/PC6/PC7 a LEDs | No confirmada |
| Función física de PC4/PC6/PC7 | No confirmada |
| Decodificación física de ROM/RAM | Muy probable |
| Uso de `7Bh` | Hipótesis |
| 8279 `E0h` | Muy probable, semántica exacta pendiente |
| HRTC exacto del 8275 | Pendiente de confirmar con el datasheet |
