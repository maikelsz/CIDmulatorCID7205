# 07 — Firmware: arranque, rutinas y errores

Este documento sigue el flujo del BIOS `2716_95.BIN` desde el reset hasta
el bucle principal, describe las rutinas principales y recoge los errores y
particularidades que afectan al comportamiento observable. Las direcciones
son las del listado `2716_95.lst`.

---

## 1. Mapa del firmware

| Rango | Contenido |
|---|---|
| `0000h-0037h` | Reset, inicialización del 8255, del 8275 y salto a `INIT_CONT` |
| `0038h-0048h` | Vector de interrupción `RST 38h` |
| `0049h-0079h` | Limpieza de RAM, prueba de RAM, pila e inicialización de variables |
| `007Ah-00A9h` | Inicialización del 8279 y del 8251 |
| `00ACh-00D2h` | Tabla de punteros de fila, variables, `EI`, cursor |
| `00D3h-0105h` | Bucle principal, control de flujo XON/XOFF |
| `0106h-0156h` | Extracción del buffer, modo local, control y ESC |
| `0157h-01A9h` | Tabla de control, parser ESC, salida a VRAM/impresora |
| `01ACh-020Ch` | Escritura en VRAM, parser ESC, modo auxiliar |
| `020Dh-02F1h` | Interrupción de teclado, tablas, modificadores, envío |
| `02F2h-03A3h` | Fin de interrupción, parpadeo/campana, interrupción de video |
| `03A4h-03F1h` | Interrupción de UART, XON/XOFF, buffer |
| `03F2h-04FFh` | Cursor, home, reverse index, borrado, impresión, scroll |
| `0500h-055Bh` | Dirección de cursor e identificación |
| `055Ch-060Bh` | Print Screen, impresión de línea, página, parpadeo, auto, tabulador |
| `060Ch-0675h` | LF, campana, scroll, cursor CRTC, `GET_CURSOR`, limpieza |
| `0676h-0690h` | `CLEAR_VARS` y prueba de RAM |
| `0691h-06BDh` | UART: TX, buffer, comprobación de XOFF |
| `06BEh-0737h` | Tecla SCR, borrado, auto impresión, impresora, error de RAM |
| `0738h-07FFh` | Tablas de control, ESC, teclado y relleno |

La ROM de programa termina en `0737h`; a partir de `0738h` solo hay tablas
y relleno. El vector `RST 38h` está en `0038h`, pero el Z80 también tiene
los vectores `RST 00h-38h`; el BIOS solo usa el `38h`.

---

## 2. Secuencia de arranque

### 2.1 Reset (`0000h`)

```
SP = 1003h
OUT (6Fh), 95h      ; 8255: PA entrada, PB salida, PC mixto
OUT (6Fh), 03h      ; BSR: set PC1
OUT (6Fh), 0Dh      ; BSR: set PC6
OUT (6Fh), 05h      ; BSR: set PC2 / INTE B
```

La pila temporal en `1003h` crece hacia abajo dentro de `1000h-1003h`.
Todavía no se ha inicializado la RAM; el BIOS solo usa esa zona como pila
para las primeras llamadas.

La palabra `95h` del 8255 se decodifica como:

* puerto A (`6Ch`) = entrada (estado);
* puerto B (`6Dh`) = salida (datos de impresora, grupo B en modo 1);
* PC4-PC7 = salida;
* PC0-PC2 = *handshake* de impresora (`/OBF`, `/ACK`, `INTR`);
* PC3 = entrada (strap de variante).

Los comandos `03h`, `0Dh` y `05h` son comandos BSR del 8255. El formato
estándar es `D3-D1` = pin y `D0` = set/reset. Por eso `03h` pone PC1,
`0Dh` pone PC6 y `05h` pone PC2. En modo 1, PC2 no es un pin de salida
libre sino el flip-flop `INTE B`; el BIOS lo habilita cuando la impresora
no responde. La función física de PC6 no está confirmada.

### 2.2 CRTC (`0013h`)

```
OUT (3Dh), 00h      ; comando Reset / Parameters
OUT (3Ch), 4Fh      ; 80 caracteres por fila
OUT (3Ch), 57h      ; 24 filas + 2 VRT
OUT (3Ch), 79h/7Bh  ; 10/12 líneas por fila según strap 6Eh bit3
OUT (3Ch), 4Ah      ; modo: M0/F1/CC00/HRTC=Ah
OUT (3Dh), E0h      ; Preset Counters
OUT (3Dh), 23h      ; Start Display (se completa en INIT_CONT)
```

La selección `79h`/`7Bh` se hace leyendo `6Eh` bit 3:

* `79h` = 10 líneas por fila, variante latina, 60 Hz;
* `7Bh` = 12 líneas por fila, variante cirílica, 50 Hz.

El comando `23h` se carga en `0033h` y se escribe **una sola vez** en
`0049h`, al entrar en `INIT_CONT`. No hay un segundo write.

### 2.3 Limpieza y prueba de RAM (`0049h-0068h`)

1. Rellena `1004h-17FFh` con `FFh`.
2. `RAM_TEST` con `BC = 5AFFh`: comprueba que cada byte es `FFh` y lo
   sustituye por `5Ah`.
3. `RAM_TEST` con `BC = A55Ah`: comprueba `5Ah` y escribe `A5h`.
4. `RAM_TEST` con `BC = 00A5h`: comprueba `A5h` y escribe `00h`.

Al final, `1004h-17FFh` queda a `00h`. Si un byte no coincide, salta a
`RAM_ERROR` (`072Eh`):

```
OUT (6Fh), 0Fh      ; BSR: set PC7
BLINK_TIMER = 0Fh
JP INIT_MEM         ; continúa el arranque
```

No hay mensaje de error, ni parada, ni código de diagnóstico. La terminal
sigue arrancando con la RAM defectuosa. Es un comportamiento **confirmado**
y una limitación importante para el diagnóstico.

### 2.4 Inicialización definitiva (`0069h-00D2h`)

```
SP = 1080h
CLEAR_VARS(1000h)   ; limpia 1000h-1032h
(1033h) = 00h
KB_WR_PTR = 1033h
KB_RD_PTR = 1033h
8279: 02h, 34h, 40h, E0h
8251: modo según straps, comando 17h
tabla de punteros de fila en 1000h-1017h
CLEAR_VARS(1020h)   ; limpia variables 1020h-1032h
flush de la UART
EI
INIT_CURSOR
```

La tabla de punteros se llena con `88h, 8Dh, 92h, ...`: el bit 7 es el
indicador de fila sucia y los 7 bits bajos son la dirección en unidades de
16 bytes. La fila 0 queda en `1080h`, la 1 en `10D0h`, etc.

`INIT_CURSOR` (`00C1h`) pone la columna a 0 y envía al 8275 el comando
`80h` con columna y fila. La fila ya es 0 porque las variables se acaban
de limpiar.

### 2.5 Bucle principal (`00D3h`)

```
MAIN:
  si LOCAL_MODE != 0 -> saltar a procesar buffer
  si SCROLL_PENDING != 0 -> esperar (bucle)
  si PRINT_SCREEN_REQ != 0 -> PRINT_SCREEN
  si KB_COUNT == 0 -> volver a MAIN
  si KB_COUNT == 10 y XOFF_SENT != 0 -> enviar XON
  GET_KEY
  KB_COUNT--
  LOCAL_TX / CONTROL / ESC_OR_CHAR
```

El bucle no tiene `HALT`: es un bucle de sondeo. Las interrupciones llenan
el buffer y el bucle lo vacía. Si `SCROLL_PENDING` está activo, el bucle
queda girando hasta que la tecla SCR lo limpia.

---

## 3. Interrupciones

### 3.1 Vector `RST 38h` (`0038h`)

```
PUSH AF / BC / DE / HL
IN A,(6Ch)
RLCA
JP C,VIDEO_IRQ     ; bit 7 = video
RLCA
JP C,UART_IRQ      ; bit 6 = UART
JP KBD_IRQ         ; si no, teclado
```

Prioridad: video > UART > teclado. Si no hay video ni UART, se asume
teclado; `KBD_IRQ` comprueba la FIFO y, si está vacía, escribe `C2h` en
`75h` y termina. Es una interrupción "espuria" tolerada.

### 3.2 Video (`031Dh`)

* Lee `VID_ROW_IDX` (`1019h`) y lo incrementa.
* Lee el puntero de fila correspondiente en `1000h + índice`.
* Si el bit 7 (sucio) está a 0, salta la fila con 40 `POP HL`.
* Si está a 1, limpia el bit, calcula la dirección
  `1000h + ((ptr & 7Fh) << 4)`, pone `SP` en esa dirección y escribe 80
  espacios (`2020h`) con 40 `PUSH HL`.
* Restaura `SP`, escribe `08h` en `6Fh` y vuelve.

Es una técnica ingeniosa: usa la pila sobre la propia VRAM para rellenar
la fila sin un bucle byte a byte. El camino de fila limpia ejecuta 40
`POP HL` para descartar los `PUSH` que no se hicieron; el `CP A` de
`0332h` deja Z=1 solo en el camino de fila sucia.

**Error latente:** `VID_ROW_IDX` se reinicia en `IRQ_END`, pero el camino
de video salta directamente a `IRQ_RET` y no pasa por `IRQ_END`. El camino
de UART también termina en `IRQ_RET`. Solo las interrupciones de teclado
pasan por `IRQ_END`, así que sin teclado el índice puede pasar de 23 y
leer bytes de las variables como si fueran punteros de fila. El emulador
lo reinicia al llegar a 24 (`request_video`). En hardware real, la
gravedad depende de si el 8275 sigue generando interrupciones de video
cuando no hay filas sucias; es un **error confirmado en el código**, con
impacto **muy probable** en el hardware.

### 3.3 UART (`03A4h`)

* Lee `5Ch`, hace `AND 7Fh`.
* Lee el estado `5Dh` y comprueba los bits 4-5 (overrun/framing). Si hay
  error, escribe `17h` en `5Dh` y usa `FFh` como marcador.
* Si el byte es XON (`11h`), limpia `XOFF_RCVD`.
* Si es XOFF (`13h`), pone `XOFF_RCVD = 2`.
* Si el buffer está lleno (`>= 51`), descarta.
* Si el contador es `>= 44` y no se ha enviado XOFF, lo envía.
* Guarda el byte en el buffer circular y vuelve.

### 3.4 Teclado (`020Dh`)

```
si KEY_LATCH != 0 -> SPECIAL_SEND
IN (75h), AND 07h
si FIFO vacía -> OUT (75h), C2h; fin
KBD_READ:
  IN (74h)
  D = modificadores (D6 Shift, D7 Ctrl)
  C = código 0-63
  si código 4,5,6 -> SPECIAL_KEY
  si código >= 60 -> SPECIAL_KEY (flechas)
  si código 3 -> KEY3
  si código 8 -> PRINT_SCREEN_REQ
  si no -> KBD_TABLE
```

`SPECIAL_KEY` envía `ESC` y guarda el código en `KEY_LATCH`. En la
siguiente interrupción, `SPECIAL_SEND` envía el segundo byte desde la tabla
latina `07B6h` y limpia `KEY_LATCH`. Por eso las flechas y PF1-PF3 envían
siempre letras latinas, incluso en la variante cirílica.

`KBD_TABLE` selecciona la tabla por `6Eh` bit 3, aplica Ctrl, Caps Lock y
Shift, y llama a `KBD_SEND`. `KBD_SEND` hace `AND 7Fh`, comprueba
`UART_TX_CHK` y escribe en `5Ch`.

### 3.5 Fin de interrupción (`02F2h`)

* `VID_ROW_IDX = 0`.
* Lee `3Dh` para confirmar/acknowledge del 8275.
* Gestiona `BLINK_TIMER` y `BLINK_ENABLE`: si el temporizador llega a 0,
  alterna PC7 (`6Eh` XOR `80h`) y, si el resultado tiene el bit 7 a 1 y el
  parpadeo está activo, recarga el temporizador con `08h`.
* Restaura registros, `EI`, `RET`.

`BELL` (`062Bh`) escribe `0Fh` en `6Fh` (PC7) y carga `BLINK_TIMER = 0Fh`.
La misma línea PC7 se usa para el pulso de campana y para la fase de
parpadeo; la separación exacta entre campana y cursor es **muy probable**,
pero no está confirmada por el hardware.

---

## 4. Rutinas principales

### 4.1 Cursor y pantalla

| Rutina | Dirección | Función |
|---|---|---|
| `SET_CURSOR` | `00C5h` | Envía `80h`, columna y fila al 8275 |
| `SET_CRTC_CURSOR` | `0647h` | Envía la posición actual al 8275 |
| `GET_CURSOR` | `0656h` | Calcula la dirección de VRAM de la posición actual |
| `CURSOR_UP` | `03F2h` | Fila--, se detiene en 0 |
| `CURSOR_DOWN` | `03FEh` | Fila++, se detiene en 23; no hace scroll |
| `CURSOR_LEFT` | `040Eh` | Columna--, se detiene en 0 |
| cursor derecha | `01B0h` | Columna++, se detiene en 79 |
| `HOME` | `041Bh` | Fila 0, columna 0 |
| `REVERSE_INDEX` | `0428h` | Fila--; en fila 0 inserta una línea |
| `CLEAR_ROW` | `0456h` | Rellena con espacios desde el cursor |
| `ERASE_LINE` | `043Ah` | Borra desde el cursor hasta el final de la línea |
| `ERASE_EOS` | `0440h` | Borra desde el cursor hasta el final de la pantalla |
| `CLEAR_SCREEN` | `05C7h` | Borra toda la pantalla y va a home |
| `SCROLL_UP` | `0635h` | Mueve los punteros de fila y limpia la última |
| `SCROLL_DOWN` | `04DFh` | Inserta una línea arriba |

`GET_CURSOR` usa la tabla de punteros de fila y la columna:

```
dirección = 1000h + ((ptr[fila] & 7Fh) << 4) + columna
```

### 4.2 Impresión

| Rutina | Dirección | Función |
|---|---|---|
| `PRINT_ONE_LINE` | `0599h` | Imprime 80 columnas + LF |
| `PRINT_CUR_LINE` | `0703h` | Imprime la línea actual sin mover el cursor |
| `PRINT_SCREEN` | `055Ch` | Imprime las 24 líneas |
| `PRN_OUT` | `05B2h` | Espera *handshake* y escribe en `6Dh` |
| `PRN_READY` | `0715h` | Comprueba PC0 y habilita `INTE B` (BSR `05h`) si no está lista |
| `PRN_CHECK` | `0726h` | Aborta el comando si la impresora no está lista |
| `AUTO_PRINT` | `06FEh` | Imprime la línea actual en los movimientos descritos en `06`, §10.4 |

### 4.3 Teclado

| Rutina | Dirección | Función |
|---|---|---|
| `KBD_IRQ` | `020Dh` | Entrada de la interrupción de teclado |
| `KBD_READ` | `0228h` | Lee `74h`, separa código y modificadores |
| `SPECIAL_KEY` | `023Dh` | Envía ESC y guarda el código |
| `SPECIAL_SEND` | `024Ch` | Envía el segundo byte desde `07B6h` |
| `KBD_TABLE` | `0274h` | Selecciona tabla latina/cirílica |
| `KBD_MOD` | `02AFh` | Caps Lock y Shift |
| `KBD_CTRL` | `02E7h` | `AND 1Fh` |
| `KBD_SEND` | `02E9h` | `AND 7Fh`, comprueba XOFF y envía |
| `KEY3` | `06BEh` | Scroll/página o clear screen |
| `TAB` | `05E5h` | Busca el siguiente tab stop |

### 4.4 UART y buffer

| Rutina | Dirección | Función |
|---|---|---|
| `UART_IRQ` | `03A4h` | Recepción, errores, XON/XOFF, buffer |
| `UART_TX_RAW` | `0691h` | Espera TxRDY y envía, sin tocar el bit 7 |
| `UART_TX` | `0697h` | Envía; fuerza bit 7 si `UART_HIGHBIT = 0` |
| `UART_TX_CHK` | `06AFh` | Comprueba TxRDY y `XOFF_RCVD` |
| `BUF_NEXT` | `06A4h` | Avanza el puntero circular, vuelve a `1033h` |

---

## 5. Variables de estado

| Dirección | Nombre | Uso |
|---|---|---|
| `1019h` | `VID_ROW_IDX` | Índice de la fila que se está limpiando |
| `101Ah` | `XOFF_SENT` | XOFF ya enviado |
| `101Bh-101Ch` | `KB_WR_PTR` | Puntero de escritura del buffer |
| `101Dh-101Eh` | `KB_RD_PTR` | Puntero de lectura del buffer |
| `101Fh` | `UART_HIGHBIT` | Strap de bit 7 de la UART |
| `1020h` | `CURSOR_ROW` | Fila lógica 0-23 |
| `1021h` | `CURSOR_COL` | Columna lógica 0-79 |
| `1022h` | `SCROLL_PENDING` | Scroll de página pendiente |
| `1023h` | `ESC_PENDING` | Estado del parser ESC (`0Dh` o `FFh`) |
| `1024h` | `CURSOR_TMP` | Primer parámetro de `ESC Y` |
| `1025h` | `PAGE_MODE` | Modo página (`0` o `0Ch`) |
| `1026h` | `KEY_LATCH` | Segundo byte pendiente de una tecla especial |
| `1027h` | `PRINT_FLAG` | Modo auxiliar/auto activo |
| `1028h` | `ROW_DIRTY` | Trabajo temporal de borrado |
| `1029h` | `XOFF_RCVD` | XOFF recibido del host (`0` o `2`) |
| `102Ah` | `AUX_MODE` | Modo auxiliar de impresora |
| `102Bh` | `AUTO_PRINT` | Impresión automática en los movimientos de cursor/LF |
| `102Dh` | `PRINT_TARGET` | Última fila a imprimir |
| `102Eh` | `GRAPH_MODE` | Modo gráfico |
| `102Fh` | `LOCAL_MODE` | Modo local (`0` o `FFh`) |
| `1030h` | `BLINK_TIMER` | Temporizador de parpadeo/campana |
| `1031h` | `BLINK_ENABLE` | Parpadeo activo (`0` o `0Ch`) |
| `1032h` | `PRINT_SCREEN_REQ` | Petición de Print Screen |
| `1033h` | `KB_COUNT` | Bytes en el buffer |
| `1034h-1066h` | `KB_BUF` | Buffer circular de 51 bytes |
| `1067h-107Fh` | — | Zona libre; pila desde `1080h` |

La pila crece hacia abajo desde `1080h`; solo hay 25 bytes antes de invadir
el buffer de teclado (`1066h`). Es un margen pequeño, pero suficiente para
las rutinas del BIOS, que no son recursivas.

---

## 6. Errores y particularidades

### 6.1 Parser ESC desplazado

Es el error más importante. El parser resta `41h` y descarta `M-U`; las
letras `V-Z` ejecutan las rutinas `L-P`, y `a-d` las rutinas `W-Z`. Las
consecuencias prácticas:

* `ESC M-U` no hacen nada. Entre ellas quedan `ESC P` (la identificación
  del VT-52), `ESC Q/R` (página) y `ESC S` (Print Screen).
* La identificación real de esta ROM es `ESC Z`, que cae en la rutina `P`
  por el corrimiento.
* `ESC V` imprime la línea; `ESC W` activa el modo auxiliar; `ESC X` no
  hace nada; `ESC Y` direcciona el cursor; `ESC Z` identifica.
* `ESC [` activa página; `ESC \` la desactiva; `ESC ]` imprime pantalla;
  `ESC ^/_` activan/desactivan la impresión automática.
* `ESC a` borra la pantalla; `ESC b` reinicializa variables; `ESC c/d`
  activan/desactivan el parpadeo.

La coincidencia afortunada es que `ESC Y` y `ESC Z` siguen haciendo lo que
un VT-52 espera, porque las rutinas `O` y `P` son precisamente dirección de
cursor e identificación.

### 6.2 Nombres invertidos

`PAGE_OFF2` y `BLINK_OFF2` no desactivan nada: almacenan `A = 0Ch` y
**activan** el modo página y el parpadeo. `PAGE_OFF` y `BLINK_OFF` sí
desactivan porque hacen `XOR A` antes de almacenar. Los nombres del listado
son engañosos; el comportamiento está confirmado por el código.

### 6.3 DLE no conmuta

`DLE` complementa el estado de `STATUS`, no el valor anterior de
`LOCAL_MODE`. Como `STATUS` bit1 es 0 en condiciones normales, `CPL`
produce `FFh` y el modo local se **activa** siempre. Una segunda `DLE`
vuelve a activarlo. Solo `LF` lo desactiva. El valor `FDh` que a veces se
cita no se alcanza en el camino normal; el valor real es `FFh`.

### 6.4 XON en el valor exacto 10

El XON se envía solo cuando `KB_COUNT == 10` y `XOFF_SENT != 0`. Como el
bucle consume un byte por iteración, el contador pasa siempre por 10 al
bajar; no es una fragilidad real en operación normal. La reanudación por
tiempo de la GUI es una red de seguridad para el host, no un parche a un
salto del firmware.

### 6.5 Índice de video sin reinicio

`VID_ROW_IDX` se reinicia en `IRQ_END`, pero el camino de video y el de
UART terminan en `IRQ_RET`. Solo las interrupciones de teclado pasan por
`IRQ_END`, así que sin teclado el índice puede desbordar la tabla de
punteros. El emulador lo reinicia al llegar a 24. Es un error confirmado
del firmware; el impacto real depende del hardware.

### 6.6 Error de RAM silencioso

`RAM_ERROR` solo pulsa PC7 y continúa. No hay código de error, ni bucle de
parada, ni mensaje en pantalla. Un terminal con RAM defectuosa arranca y
puede fallar de forma intermitente.

### 6.7 La tecla DEL como salida de emergencia

Si `PRINT_FLAG != 0` (modo auxiliar o auto impresión), la tecla DEL
(código 59, byte `7Fh`) limpia `AUX_MODE`, `AUTO_PRINT` y `PRINT_FLAG` y
**no envía nada** al host. Si `PRINT_FLAG = 0`, envía `7Fh` normalmente.
Es una salida de emergencia no documentada.

### 6.8 `CP 5Fh`: el caso de `Ъ` / `_`

Antes de aplicar Shift/Caps, `KBD_TABLE` comprueba si el byte de la tabla
es `5Fh`. Si lo es, lo envía directamente. Por eso:

* la tecla `—` (código 55, posición probable de `Ъ`) envía `5Fh`
  siempre, con o sin Shift;
* en la variante latina, la misma tecla envía `_` siempre;
* no se puede escribir la `ъ` minúscula (`7Fh`) con esa tecla.

### 6.9 Shift + 0

El BIOS excluye expresamente el byte `30h` de la lógica de Shift. Por eso
Shift+`0` produce `0`, no `=` ni `)`. El `=` se obtiene con Shift+`-`,
como muestra la tecla `- =`. La foto confirma que la tecla `0` no lleva
`=`; la lectura anterior `0 =` era incorrecta. No hay discrepancia entre
la leyenda y el firmware.

### 6.10 Ctrl tiene prioridad sobre Shift

`KBD_TABLE` comprueba D7 (Ctrl) antes de aplicar Shift. Si se pulsan
Ctrl+Shift+letra, se envía el código de control (`AND 1Fh`), no la
mayúscula. Es coherente con un terminal, pero conviene tenerlo en cuenta.

### 6.11 Identificación con efecto secundario

`ESC Z` llama a `PRN_READY`, que escribe `00h` en `6Dh` y, si la impresora
no está lista, ejecuta el BSR `05h` (INTE B). La identificación no es una
operación "solo lectura": toca el puerto de impresora. Es un efecto
secundario confirmado.

### 6.12 Impresora sin tiempo de espera

`PRN_OUT` espera indefinidamente a que `6Eh` bit0 sea 1. Si la impresora
no responde, el BIOS se cuelga en el bucle. `PRN_READY` sí tiene un
retardo finito (256 iteraciones) antes de declarar "no lista".

### 6.13 `ESC b` no es un reset completo

El reset suave `ESC b` reconstruye la tabla de punteros, limpia
`1020h-1032h`, hace flush de la UART, ejecuta `EI` y vuelve al cursor a
home mediante `INIT_CURSOR` (sí actualiza el 8275). Sin embargo, **no
borra la VRAM de inmediato**: marca las 24 filas como sucias y la
interrupción de video las limpia en los cuadros siguientes. Tampoco
limpia `KB_COUNT` ni los punteros del buffer circular, ni reinicializa el
8255, el 8275 o el 8279. Los caracteres pendientes pueden seguir
procesándose después del reset.

---

## 7. Resumen de certeza

| Elemento | Certeza |
|---|---|
| Secuencia de arranque y valores `95h,03h,0Dh,05h` | Confirmado |
| CRTC `4Fh,57h,79h/7Bh,4Ah`, comandos `E0h/23h` | Confirmado |
| Limpieza `1004h-17FFh` y prueba `FF/5A/A5/00` | Confirmado |
| `SP=1080h`, pila de 25 bytes | Confirmado |
| Vector `RST 38h`, prioridad video/UART/teclado | Confirmado |
| Relleno de fila con la pila sobre la VRAM | Confirmado |
| `VID_ROW_IDX` sin reinicio en el camino de video | Confirmado (código); impacto real, muy probable |
| `RAM_ERROR` continúa el arranque | Confirmado |
| Parser ESC desplazado | Confirmado |
| `PAGE_OFF2`/`BLINK_OFF2` activan | Confirmado |
| DLE activa y LF desactiva; no conmuta | Confirmado |
| XON solo en 10 y con `XOFF_SENT != 0` | Confirmado; no es fragilidad en operación normal |
| `CP 5Fh` evita Shift/Caps | Confirmado |
| DEL limpia aux/auto si `PRINT_FLAG != 0` | Confirmado |
| `ESC Z` toca el puerto de impresora | Confirmado |
| `PRN_OUT` sin timeout | Confirmado |
| 8255 grupo B modo 1; PC2 = `INTE B` | Confirmado por la palabra `95h` |
| PC7 = campana/parpadeo | Muy probable; función física no medida |
| `ESC b` va a home y no borra la VRAM de inmediato | Confirmado |
| `ESC b` no limpia `KB_COUNT` ni el buffer | Confirmado |
| CRTC `23h` se escribe una sola vez | Confirmado |
