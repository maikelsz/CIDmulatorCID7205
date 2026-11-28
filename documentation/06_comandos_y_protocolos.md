# 06 — Comandos y protocolos

Este documento describe el protocolo de la CID-7205 / SM-7213 tal como lo
implementa el BIOS `2716_95.BIN`. La terminal es una **terminal tonta**:
recibe caracteres por la UART, los interpreta y los dibuja; el teclado
envía caracteres al host, pero no los dibuja localmente. No hay edición de
línea, búfer de pantalla ni un lenguaje de comandos con parámetros
múltiples más allá del direccionamiento de cursor.

La referencia principal es el listado `2716_95.lst`. Cada afirmación se
marca como **confirmada por el código**, **muy probable** o **hipótesis**.

---

## 1. Modelo de comunicación

```
Host ── serie S2 ── 8251 ── Z80 ── 8275 ── monitor
                              │
                              ├── 8279 ── teclado
                              └── 8255 ── impresora / IRPR
```

* El host envía bytes a la terminal por la UART (`5Ch` datos, `5Dh`
  control/estado).
* El teclado envía bytes al host por la misma UART. El BIOS no los dibuja;
  el host debe devolverlos (eco) para que aparezcan en pantalla.
* La terminal no tiene un modo de bloque ni de línea: cada byte recibido
  se procesa en el bucle principal y se dibuja o se ejecuta de inmediato.
* El control de flujo es **XON/XOFF** para los datos host → terminal: la
  terminal envía XOFF cuando su buffer se llena y XON cuando baja a 10
  bytes. En el sentido contrario, la terminal acepta XON/XOFF del host
  para pausar el teclado.
* La impresora es una salida paralela independiente, controlada por el
  8255 y por comandos ESC.

El canal serie es asíncrono. El 8251 se programa al arrancar con uno de
estos modos, según los straps leídos en `6Ch`:

| Strap `6Ch` bit 0 | Strap `6Ch` bit 3 | Palabra | Modo | Certeza |
|---:|---:|---:|---|---|
| 1 | — | `4Eh` | 8N1 | Confirmado |
| 0 | 0 | `5Ah` | 7E1 | Confirmado |
| 0 | 1 | `7Ah` | 7O1 | Confirmado |

Después escribe `17h` (habilitar TX/RX, limpiar errores). La velocidad en
baudios no se puede deducir del BIOS: depende del reloj externo del 8251.
Se marca como **hipótesis** hasta medir la placa.

El bit 3 del strap también decide si el bit 7 transmitido se deja como está
o se fuerza a marca (`1`). En recepción, el BIOS siempre hace `AND 7Fh`, de
modo que el bit 7 de los bytes recibidos se descarta.

---

## 2. Camino de recepción

```
UART_IRQ (03A4h)
  ├─ IN (5Ch)              ; byte recibido
  ├─ AND 7Fh               ; descarta bit 7
  ├─ comprueba errores     ; overrun/framing -> 0xFF
  ├─ XON (11h) / XOFF (13h)
  └─ buffer circular 1034h-1066h, contador 1033h
        │
        ▼
MAIN (00D3h)
  ├─ si LOCAL_MODE != 0 -> LOCAL_TX (0114h)
  └─ GET_KEY (0106h)
        ├─ código 07h-0Dh -> tabla de control (0738h)
        ├─ ESC (1Bh)      -> ESC_PENDING (1023h)
        └─ imprimible     -> ESC_OR_CHAR / PUT_VRAM
```

El buffer circular tiene **51 bytes** (`1034h-1066h`). El contador
`KB_COUNT` está en `1033h`. El puntero de escritura es `101Bh-101Ch` y el
de lectura `101Dh-101Eh`.

### 2.1 Desbordamiento y control de flujo

| Situación | Acción | Certeza |
|---|---|---|
| `KB_COUNT >= 51` (`33h`) | El byte se descarta | Confirmado |
| `KB_COUNT >= 44` (`2Ch`) y `XOFF_SENT = 0` | Envía XOFF (`13h`) al host y marca `XOFF_SENT` | Confirmado |
| `KB_COUNT == 10` (`0Ah`) y `XOFF_SENT != 0` | Envía XON (`11h`) y limpia `XOFF_SENT` | Confirmado |
| Llega XON (`11h`) del host | `XOFF_RCVD = 0` | Confirmado |
| Llega XOFF (`13h`) del host | `XOFF_RCVD = 2` (valor distinto de cero) | Confirmado |
| `XOFF_RCVD != 0` | `UART_TX_CHK` cancela el envío del teclado | Confirmado |

El XON solo se envía cuando el contador vale **exactamente 10** y
`XOFF_SENT != 0`. Como el bucle principal consume un byte por iteración,
el contador pasa necesariamente por 10 al bajar; no es una fragilidad real
en operación normal. Solo sería un problema si el contador se modificara a
saltos, cosa que no ocurre. La GUI del emulador mantiene una reanudación
de seguridad por si el host pierde el XON, pero no porque el firmware
salte el valor 10.

`XOFF_RCVD` vale `2`, no `1`: es el resultado de `SUB 11h` sobre `13h`.
Cualquier valor distinto de cero se trata igual.

---

## 3. Códigos de control (07h-0Dh)

La tabla `0738h` contiene siete punteros, uno por cada código de control:

| Código | Nombre | Rutina | Efecto | Certeza |
|---:|---|---|---|---|
| `07h` | BEL | `BELL` (`062Bh`) | Pone PC7 a 1 (BSR `0Fh`) y carga `BLINK_TIMER = 0Fh`; el temporizador alterna PC7 | Confirmado |
| `08h` | BS | `CURSOR_LEFT` (`040Eh`) | Mueve el cursor a la izquierda; **no borra** | Confirmado |
| `09h` | TAB | `TAB` (`05E5h`) | Avanza al siguiente tab stop | Confirmado |
| `0Ah` | LF | `LINE_FEED` (`060Ch`) | Baja una fila; en la última, scroll o página | Confirmado |
| `0Bh` | VT | `MAIN` | No hace nada | Confirmado |
| `0Ch` | FF | `MAIN` | No hace nada | Confirmado |
| `0Dh` | CR | `INIT_CURSOR` (`00C1h`) | Columna = 0; la fila no cambia | Confirmado |

### 3.1 BS no borra

`BS` ejecuta `CURSOR_LEFT`, que solo decrementa la columna. Para borrar de
verdad hace falta la secuencia `BS + espacio + BS` o el comando de borrado
de línea. Es una diferencia importante respecto a un terminal de bloque.

### 3.2 Tabulador

Los tab stops son fijos, cada 8 columnas:

```
08h, 10h, 18h, 20h, 28h, 30h, 38h, 40h, 48h
```

`TAB` busca el primer stop **mayor** que la columna actual. Si la columna
ya está en `4Fh` (79), no hace nada; si está entre el último stop y 79,
avanza una columna. La columna nunca se sale de 79.

### 3.3 CR y LF

* `CR` pone la columna a 0 y conserva la fila.
* `LF` incrementa la fila; si ya está en la fila 23:
  * con `PAGE_MODE = 0`, hace scroll up y deja el cursor en la fila 23;
  * con `PAGE_MODE != 0`, activa `SCROLL_PENDING` y **no** hace scroll.
* El host debe enviar `CR + LF` para reproducir el comportamiento de una
  terminal normal. El eco del emulador lo hace automáticamente.

---

## 4. Caracteres imprimibles y modo gráfico

### 4.1 Modo normal

* Los códigos `00h-1Fh` se ignoran en modo normal, salvo los controles
  `07h-0Dh` (tabla de control), `10h` (DLE, modo local) y `1Bh` (ESC),
  que tienen su propio camino.
* El código `7Fh` se ignora.
* Los códigos `20h-7Eh` se escriben tal cual en la VRAM.
* El bit 7 se descarta antes de procesar: `80h-FFh` se tratan como
  `00h-7Fh`.

### 4.2 Modo gráfico (`ESC F`)

`ESC F` activa `GRAPH_MODE`; `ESC G` lo desactiva. En modo gráfico el
tratamiento cambia:

| Código recibido | Código escrito | Certeza |
|---:|---:|---|
| `00h-5Dh` | El mismo código | Confirmado |
| `5Eh` | `20h` (espacio) | Confirmado |
| `5Fh` | `00h` | Confirmado |
| `60h-7Eh` | `01h-1Fh` | Confirmado |
| `7Fh` | Ignorado | Confirmado |

La comprobación de `7Fh` se hace **antes** de mirar `GRAPH_MODE`, así que
`7Fh` nunca se dibuja. Los controles `07h-0Dh` siguen ejecutándose como
tales; los demás códigos bajos (`00h-06h`, `0Eh-1Ah`) pueden llegar a la
VRAM en modo gráfico, aunque el uso normal es enviar `5Fh-7Eh` para
dibujar los pseudográficos `00h-1Fh`.

---

## 5. Secuencias ESC

### 5.1 El parser y su corrimiento

El parser está en `ESC_PENDING` (`01BDh`) y `ESC_LETTER` (`01CAh`). Resta
`41h` a la letra recibida y usa el resultado como índice de la tabla
`0746h`. El código tiene un error de aritmética:

```
A-L  -> índice correcto (0-11)
M-U  -> se descartan
V-Z  -> índice 11-15 (L-P)
[ \ ] ^ _ ` -> índice 16-21 (Q-V)
a b c d -> índice 22-25 (W-Z)
e-z  -> se descartan
```

El efecto es que las letras `M` a `U` no ejecutan nada, y las letras
`V` a `Z` ejecutan las rutinas que la tabla asigna a `L` a `P`. Las
minúsculas `a-d` ejecutan las rutinas de `W-Z`. Es un **error confirmado
por el código**, no una variante intencionada.

La consecuencia más importante: `ESC Y` y `ESC Z` siguen funcionando como
en un VT-52, porque `Y` cae en la rutina `O` (dirección de cursor) y `Z`
en la rutina `P` (identificación). Las letras `M-U`, en cambio, quedan
muertas; entre ellas están `P` (identificación), `Q`/`R` (página) y
`S` (Print Screen), que solo se alcanzan con `[ \ ]`.

### 5.2 Tabla efectiva

| Secuencia | Rutina efectiva | Efecto | Certeza |
|---|---|---|---|
| `ESC A` | `CURSOR_UP` | Cursor arriba; se detiene en fila 0 | Confirmado |
| `ESC B` | `CURSOR_DOWN` | Cursor abajo; se detiene en fila 23 | Confirmado |
| `ESC C` | cursor derecha (`01B0h`) | Cursor a la derecha; se detiene en columna 79 | Confirmado |
| `ESC D` | `CURSOR_LEFT` | Cursor a la izquierda; se detiene en columna 0 | Confirmado |
| `ESC E` | `CLEAR_SCREEN` | Borra la pantalla y va a home | Confirmado |
| `ESC F` | `ALT_ON` | Activa `GRAPH_MODE` | Confirmado |
| `ESC G` | `ALT_OFF` | Desactiva `GRAPH_MODE` | Confirmado |
| `ESC H` | `HOME` | Fila 0, columna 0 | Confirmado |
| `ESC I` | `REVERSE_INDEX` | Cursor arriba; en fila 0 inserta una línea | Confirmado |
| `ESC J` | `ERASE_EOS` | Borra desde el cursor hasta el final de la pantalla | Confirmado |
| `ESC K` | `ERASE_LINE` | Borra desde el cursor hasta el final de la línea | Confirmado |
| `ESC L` | `PRINT_LINE` | Imprime la línea actual | Confirmado |
| `ESC V` | `PRINT_LINE` | Igual que `ESC L` (alias por el corrimiento) | Confirmado |
| `ESC W` | `AUX_ON` | Activa el modo auxiliar de impresora | Confirmado |
| `ESC X` | `MAIN` | No hace nada fuera del modo auxiliar | Confirmado |
| `ESC Y` | `ESC_O` | Prefijo de dirección de cursor (véase §6) | Confirmado |
| `ESC Z` | `IDENT` | Identificación (véase §7) | Confirmado |
| `ESC [` | `PAGE_OFF2` | `PAGE_MODE = 0Ch` (activa el modo página) | Confirmado |
| `ESC \` | `PAGE_OFF` | `PAGE_MODE = 0` (desactiva el modo página) | Confirmado |
| `ESC ]` | `PRINT_SCREEN` | Vuelca la pantalla a la impresora | Confirmado |
| `ESC ^` | `AUTO_ON` | Activa la impresión automática al hacer scroll | Confirmado |
| `ESC _` | `AUTO_OFF` | Desactiva la impresión automática | Confirmado |
| `` ESC ` `` | `MAIN` | No hace nada | Confirmado |
| `ESC a` | `CLEAR_SCREEN` | Borra la pantalla y va a home | Confirmado |
| `ESC b` | `00ACh` | Reconstruye punteros de fila, limpia `1020h-1032h`, hace flush de la UART y va a home (reset suave) | Confirmado |
| `ESC c` | `BLINK_OFF2` | `BLINK_ENABLE = 0Ch` (activa el parpadeo) | Confirmado |
| `ESC d` | `BLINK_OFF` | `BLINK_ENABLE = 0` (desactiva el parpadeo) | Confirmado |
| `ESC M`-`ESC U` | — | Ignoradas | Confirmado |
| `ESC e`-`ESC z` | — | Ignoradas | Confirmado |

Los nombres `PAGE_OFF2` y `BLINK_OFF2` son engañosos: la rutina que el
listado llama `PAGE_OFF2` **activa** el modo página, porque el parser deja
`A = 0Ch` antes de saltar a la tabla y la rutina almacena `A` sin
modificarlo. Del mismo modo, `BLINK_OFF2` **activa** el parpadeo con
`A = 0Ch`; `BLINK_OFF` sí lo desactiva porque hace `XOR A` antes.

**`ESC b` en detalle.** Salta a `00ACh`, el mismo punto que sigue a la
inicialización del 8275. Reconstruye la tabla de punteros de fila, limpia
`1020h-1032h`, hace flush de la UART, ejecuta `EI` y vuelve al cursor a
home mediante `INIT_CURSOR`. **No borra la VRAM de inmediato**: marca las
24 filas como sucias y la interrupción de video las limpia en los cuadros
siguientes. Tampoco limpia `KB_COUNT` (`1033h`) ni los punteros del buffer
circular, así que los caracteres pendientes pueden seguir procesándose.
No es un reset completo: el 8255, el 8275 y el 8279 conservan su estado.

### 5.3 Comparación con VT-52

El subconjunto implementado se parece al VT-52:

| Función VT-52 | Comando VT-52 | Comando efectivo aquí | Estado |
|---|---|---|---|
| Cursor arriba/abajo/derecha/izquierda | `ESC A/B/C/D` | `ESC A/B/C/D` | Funciona |
| Borrar pantalla | `ESC E` | `ESC E` | Funciona |
| Gráficos on/off | `ESC F/G` | `ESC F/G` | Funciona |
| Home | `ESC H` | `ESC H` | Funciona |
| Reverse index | `ESC I` | `ESC I` | Funciona |
| Borrar hasta el final | `ESC J` | `ESC J` | Funciona |
| Borrar línea | `ESC K` | `ESC K` | Funciona |
| Dirección de cursor | `ESC Y r c` | `ESC Y r c` | Funciona |
| Identificación | `ESC Z` | `ESC Z` | Funciona |
| Imprimir línea | — | `ESC L` / `ESC V` | Extensión |
| Modo auxiliar | — | `ESC W` | Extensión |
| Modo página | — | `ESC [` / `ESC \` | Extensión |
| Print Screen | — | `ESC ]` | Extensión |
| Auto impresión | — | `ESC ^` / `ESC _` | Extensión |

No es un VT-100: no hay secuencias CSI (`ESC [` como introductor de
parámetros), ni atributos, ni modo de aplicación del teclado, ni
respuesta de estado. El `ESC [` de esta ROM es un comando de un solo byte
para activar el modo página, no el inicio de una secuencia CSI.

---

## 6. Dirección de cursor: `ESC Y`

La forma efectiva es:

```
ESC Y <fila + 20h> <columna + 20h>
```

Ejemplo para la fila 5, columna 10:

```
1Bh 59h 25h 2Ah
```

Detalles confirmados:

* El primer parámetro se guarda en `CURSOR_TMP`; si es menor que `20h`,
  la secuencia se cancela.
* El primer parámetro se limita a `37h` (fila 23) si llega más alto.
* El segundo parámetro se interpreta como columna; si es menor que `20h`,
  la secuencia se cancela. Se limita a `4Fh` (columna 79).
* La fila y la columna se escriben en `1020h`/`1021h` y se envían al 8275
  con el comando `80h` (columna, fila).
* No hay parámetros de atributos ni de origen.

La variante `ESC O` que sugiere el nombre de la rutina (`ESC_O`) está
**muerta**: la letra `O` cae en el rango ignorado `M-U`. La letra que
realmente llega a la rutina es `Y`.

---

## 7. Identificación: `ESC Z`

`ESC Z` ejecuta `IDENT` (`0543h`):

1. Envía `ESC` y `/` por la UART.
2. Comprueba la impresora con `PRN_READY`.
3. Si la impresora está lista, envía `L`; si no, envía `K`.

Respuestas posibles:

| Estado de la impresora | Respuesta |
|---|---|
| Lista (PC0 = 1) | `ESC / L` |
| No lista (PC0 = 0) | `ESC / K` |

La respuesta sale por `UART_TX_RAW`, que no comprueba `XOFF_RCVD`; por eso
la identificación funciona aunque el terminal haya recibido un XOFF. El
efecto secundario es que `PRN_READY` escribe `00h` en el puerto de datos de
la impresora y, si no está lista, ejecuta el BSR `05h`, que en modo 1
habilita `INTE B` (no escribe el pin `INTR`).

Ninguna tecla del teclado reducido envía `ESC Z`. La identificación solo se
puede pedir desde el host.

---

## 8. Modo página y scroll

`PAGE_MODE` está en `1025h`.

* `ESC [` lo activa con el valor `0Ch` (distinto de cero).
* `ESC \` lo desactiva con `0`.
* `ESC Q` y `ESC R` (las teclas PF2/PF3) **no** lo cambian: caen en el
  rango ignorado `M-U`.

Cuando el cursor está en la fila 23 y llega un `LF`:

| `PAGE_MODE` | Efecto |
|---:|---|
| 0 | `AUTO_PRINT` (si está activo), scroll up y cursor en fila 23 |
| != 0 | `SCROLL_PENDING = PAGE_MODE` y el bucle principal queda esperando |

Con `SCROLL_PENDING` activo, la tecla `СБТ/SCR` (código 3) hace:

* sin Shift: scroll up y limpia `SCROLL_PENDING`;
* con Shift: borra la pantalla y limpia `SCROLL_PENDING`.

La tecla SCR no envía nada al host. Si no hay `SCROLL_PENDING`, no hace
nada. Es el modo "página" de la terminal: el host puede llenar la pantalla
y esperar a que el operador pulse SCR para continuar.

---

## 9. Modo local: DLE (`10h`)

`DLE` se procesa en `CONTROL` (`012Eh`):

```
si STATUS bit1 = 0:
    LOCAL_MODE = ~STATUS & 02h  ->  FFh
```

Es decir:

* `DLE` **activa** el modo local; no lo conmuta. Una segunda `DLE` vuelve
  a escribir `FFh`.
* Si `STATUS` bit1 = 1 (salida local no lista), `DLE` no hace nada.
* En modo local, cada carácter recibido se escribe en el puerto `7Bh`
  (`LOCAL_OUT`) en lugar de la VRAM. El BIOS espera a que `STATUS` bit1 = 0
  antes de cada escritura.
* `LF` (`0Ah`) **sale del modo local y se consume**: no se ejecuta como
  salto de línea ni se escribe en `7Bh`. Es la única forma de abandonar el
  modo local desde el flujo de datos.
* `ESC` y los demás controles no tienen ningún tratamiento especial en
  modo local: se envían a `7Bh` como cualquier otro byte, salvo el LF.

El `CPL` del firmware es la causa de que el modo local no sea un toggle:
complementa el estado de `STATUS`, no el valor anterior de `LOCAL_MODE`.
El valor almacenado es `FFh`, no `FDh`. Es un **error confirmado**.

El modo local **no es eco local**. No devuelve nada al host ni dibuja en la
VRAM: desvía la salida a un puerto externo. El eco que usa el emulador es
una función del emulador, no del BIOS (véase `08_emulacion_y_verificacion.md`).

La función exacta del puerto `7Bh` y del dispositivo conectado a él es una
**hipótesis**: podría ser una impresora local, un dispositivo de cassette o
una salida de diagnóstico. El BIOS solo lo escribe.

---

## 10. Impresora y modo auxiliar

### 10.1 Handshake

La impresora se conecta al 8255 en modo 1 (grupo B):

* `6Dh` = datos (puerto B);
* `6Eh` bit 0 = `/OBF` (activo en bajo; 1 = sin byte pendiente, lista);
* `6Eh` bit 1 = `/ACK` (entrada, no consultada);
* `6Eh` bit 2 = `INTR` (salida; el BSR `05h` controla `INTE B`);
* `6Fh` = control (palabra de modo y comandos BSR).

`PRN_READY` (`0715h`):

1. Escribe `00h` en `6Dh` como sonda.
2. Espera 256 iteraciones.
3. Lee `6Eh` bit 0.
4. Si es 1, vuelve con carry = 1 (lista).
5. Si es 0, escribe `05h` en `6Fh` (BSR: set PC2 / INTE B) y vuelve con
   carry = 0.

`PRN_OUT` (`05B2h`) espera a que `6Eh` bit 0 sea 1 y escribe el byte en
`6Dh`. No tiene tiempo de espera: si la impresora no responde, el BIOS se
queda en el bucle.

### 10.2 Comandos

| Comando | Efecto | Requisito |
|---|---|---|
| `ESC L` / `ESC V` | Imprime la línea actual (80 columnas + LF) | Impresora lista |
| `ESC ]` | Imprime toda la pantalla (24 líneas) | Impresora lista |
| `ESC W` | Activa el modo auxiliar | Impresora lista |
| `ESC X` | Sale del modo auxiliar | Estar en modo auxiliar |
| `ESC ^` | Activa la impresión automática en los movimientos descritos | Impresora lista |
| `ESC _` | Desactiva la impresión automática | — |
| Tecla COPY (código 8) | Petición de Print Screen | Impresora lista |

`PRINT_ONE_LINE` imprime 80 caracteres y luego un `LF` (`0Ah`). No envía
`CR`; el formato exacto depende de la impresora. El volcado de pantalla
completo produce 24 × 81 = 1944 bytes.

### 10.3 Modo auxiliar

En modo auxiliar (`AUX_MODE != 0`):

* los caracteres recibidos se envían a la impresora en lugar de la VRAM;
* los controles `07h-0Dh` también se envían a la impresora, sin ejecutarse;
* `ESC` + carácter se envía al **host por la UART** como `ESC` + carácter,
  no a la impresora (`AUX_ESC`, `01F0h`);
* `ESC X` es la única excepción: sale del modo auxiliar y no se reenvía.

Es un modo "transparente" para volcar texto a la impresora. La tecla DEL
(código 59) también limpia `AUX_MODE`, `AUTO_PRINT` y `PRINT_FLAG` si
`PRINT_FLAG != 0`, sin enviar nada al host. Es una salida de emergencia
del modo auxiliar/automático.

### 10.4 Impresión automática

`ESC ^` activa `AUTO_PRINT`; `ESC _` lo desactiva. Cuando está activo, el
BIOS imprime automáticamente antes de:

* bajar el cursor con `ESC B`, salvo que ya esté en la fila 23;
* un `LF` que no está en la última fila;
* un `LF` en la última fila cuando `PAGE_MODE = 0` (antes del scroll);
* un `ESC Y` que mueve el cursor a una fila inferior, en cuyo caso imprime
  el rango de filas recorrido.

La tecla `СБТ/SCR` **no** llama a `AUTO_PRINT`: si hay `SCROLL_PENDING`,
hace scroll o borra la pantalla sin imprimir. `ESC ]` (Print Screen)
tampoco pasa por `AUTO_PRINT`; imprime la pantalla completa por su propio
camino.

Es útil para conservar un registro de la pantalla en papel, pero no debe
confundirse con un registro continuo: solo dispara en los movimientos
descritos.

---

## 11. Flujo XON/XOFF

El control de flujo es principalmente en el sentido host → terminal. La
terminal envía XOFF cuando su buffer se llena y XON cuando el contador
baja a 10:

```
host ── datos ──► terminal
terminal ── XOFF (13h) ──► host    cuando KB_COUNT >= 44
terminal ── XON  (11h) ──► host    cuando KB_COUNT == 10 y XOFF_SENT != 0
```

El host debe detenerse al recibir XOFF y reanudar al recibir XON. Si el
host sigue enviando, la terminal descarta los bytes que lleguen con el
buffer lleno (`KB_COUNT >= 51`). Como el contador baja de uno en uno, el
valor 10 se alcanza siempre; el caso de borde no es una fragilidad
práctica.

La terminal también reacciona al XON/XOFF que recibe del host:

* XON (`11h`) limpia `XOFF_RCVD`;
* XOFF (`13h`) pone `XOFF_RCVD = 2`;
* mientras `XOFF_RCVD != 0`, el teclado no transmite (`UART_TX_CHK`), pero
  la identificación y los propios XON/XOFF sí pueden salir.

Esto permite que el host detenga el teclado si no puede procesar más
entrada. No es un control de flujo de la impresora.

---

## 12. Resumen de certeza

| Elemento | Certeza |
|---|---|
| 80×24, buffer de 51 bytes, XOFF en 44, XON en 10 | Confirmado por el código |
| XON solo con contador exactamente 10 y `XOFF_SENT != 0` | Confirmado; no es fragilidad en operación normal |
| `XOFF_RCVD = 2` | Confirmado |
| `BS` no borra; solo mueve a la izquierda | Confirmado |
| `CR` solo pone columna 0; `LF` baja o hace scroll | Confirmado |
| Tab stops cada 8 columnas | Confirmado |
| `ESC A-L`, `ESC Y`, `ESC Z` funcionales | Confirmado |
| `ESC M-U` ignoradas | Confirmado |
| `ESC V-Z` ejecutan rutinas `L-P` | Confirmado |
| `ESC [` activa página; `ESC \` la desactiva | Confirmado |
| `ESC c` activa parpadeo; `ESC d` lo desactiva | Confirmado |
| `ESC W` entra en auxiliar; `ESC X` sale | Confirmado |
| `ESC Z` responde `ESC / L` o `ESC / K` | Confirmado |
| `ESC Y` usa offset `20h` y límites 23/79 | Confirmado |
| `ESC b` no borra la VRAM de inmediato; marca filas sucias | Confirmado |
| `ESC b` no limpia `KB_COUNT` ni los punteros del buffer | Confirmado |
| `AUTO_PRINT` no se dispara con SCR ni con `ESC ]` | Confirmado |
| `AUX_ESC` envía `ESC` + carácter al host, no a la impresora | Confirmado |
| DLE activa modo local; LF lo desactiva y se consume | Confirmado |
| DLE no conmuta (bug del `CPL`) | Confirmado |
| 8255 grupo B en modo 1; PC2 es `INTE B`, no una alarma | Confirmado |
| Puerto `7Bh` y dispositivo local | Hipótesis |
| Velocidad en baudios | Hipótesis (depende del reloj externo) |
| Formato físico S2 (RS-232 o lazo de corriente) | Muy probable / sin medir |
| La impresora usa 80 columnas + LF | Confirmado por el código; formato real de la impresora, hipótesis |
