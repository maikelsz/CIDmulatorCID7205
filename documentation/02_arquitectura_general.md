# 02 — Arquitectura general

## 1. Diagrama de bloques

```mermaid
flowchart LR
    CPU["Z80 / clon<br/>U880 o KR1858VM1 (?)"]
    ROM["2716_95<br/>BIOS 2 KB<br/>0000h-07FFh"]
    RAM["RAM 2 KB<br/>1000h-17FFh<br/>variables + VRAM"]
    CG["2716_G<br/>chargen 2 KB<br/>2 bancos × 128 glifos"]
    CRTC["8275 / KR580VG75<br/>CRTC"]
    KBDC["8279 / KR580VV79<br/>teclado"]
    UART["8251 / KR580VV51<br/>serie S2"]
    PPI["8255 / KR580VV55A<br/>impresora / IRPR"]
    VID["Etapa de video<br/>compuesto + TTL RGB"]
    MON["Monitor CRT<br/>640×240 / 640×288"]
    KEY["Matriz de teclado<br/>+ Shift/Ctrl/Caps"]
    PRN["Impresora paralela"]
    IRPR["IRPR / SM"]
    HOST["Host / computadora<br/>serie S2"]

    CPU <--> ROM
    CPU <--> RAM
    CPU <--> CRTC
    CPU <--> KBDC
    CPU <--> UART
    CPU <--> PPI
    CRTC --> CG
    CG --> VID
    CRTC --> VID
    VID --> MON
    KBDC <--> KEY
    UART <--> HOST
    PPI --> PRN
    PPI <--> IRPR
    RAM <--> CRTC
```

### 1.1 Diagrama ASCII (para visores sin Mermaid)

```
                 +-------------------+
                 |   Z80 / clon      |
                 |   CPU             |
                 +----+----+----+----+
                      |    |    |
        +-------------+    |    +-------------+
        |                  |                  |
   +----v----+        +----v----+        +----v----+
   | 2716_95 |        | RAM 2KB |        | 8255    |
   | BIOS    |        | 1000-17 |        | PPI     |
   +---------+        +----+----+        +----+----+
                           |                  |
                     +-----v-----+       +----+----+
                     | 8275 CRTC |       | impresora|
                     +-----+-----+       | IRPR     |
                           |             |          |
                     +-----v-----+       +---------+
                     | 2716_G    |
                     | chargen   |
                     +-----+-----+
                           |
                     +-----v-----+
                     | video     |
                     | comp/RGB  |
                     +-----+-----+
                           |
                     +-----v-----+
                     | CRT       |
                     +-----------+

   +----------+   +----------+   +----------+
   | 8279     |   | 8251     |   | teclado  |
   | teclado  |   | UART S2  |   | matriz   |
   +----------+   +----------+   +----------+
```

![Diagrama de bloques de la CID-7205 / SM-7213](fotos/arquitectura_CM7213.png)

*Figura 1. Arquitectura general. Las líneas gruesas son los buses; las
cajas grises son bloques físicos o externos. La función de PC4/PC6/PC7 y
los LEDs no está confirmada.*

---

## 2. Los chips y su función

| Chip | Clon probable | Puertos | Función en el 7213 | Evidencia |
|---|---|---|---|---|
| Z80 | U880 (RDA) / KR1858VM1 / T34VM1 (URSS) (?) | — | CPU, bus de 16 bits, E/S de 8 bits | El BIOS es código Z80 nativo; los opcodes y el uso de `RST 38h`, `IM 1`, `DJNZ`, etc. son Z80 |
| 2716 | K573RF2 / KR573RF2 (?) | `0000h-07FFh` | BIOS de 2 KB | Contenido y tamaño |
| RAM 2 KB | 2114 / 6116 / K537RU2 (?) | `1000h-17FFh` | Variables, buffer, VRAM | El BIOS direcciona 2 KB y prueba `1004h-17FFh` |
| 2716 | K573RF2 (?) | dirección de carácter + línea | Generador de caracteres, 2 bancos | 2048 bytes, 128 glifos × 8 bytes × 2 bancos |
| 8275 | KR580VG75 | `3Ch/3Dh` | CRTC: timing, filas, cursor, atributos | Secuencia de inicialización y parámetros |
| 8279 | KR580VV79 | `74h/75h` | Controlador de teclado, FIFO, scan | Secuencia `02h,34h,40h,E0h` y lectura de `74h/75h` |
| 8251 | KR580VV51 | `5Ch/5Dh` | UART serie S2 | Modos 8N1/7E1/7O1, TxRDY/RxRDY, XON/XOFF |
| 8255 | KR580VV55A | `6Ch-6Fh` | PPI: estado, impresora, IRPR, straps y salidas | Palabras de control `95h` y BSR `03h,0Dh,05h,09h,08h,0Fh` |

Las designaciones soviéticas son las equivalentes habituales de la familia
KR580; la correspondencia exacta con los chips montados en el 7213 no está
confirmada por una foto de la placa. En la CPU hay una tercera posibilidad:
el **U880** de la RDA, clon del Z80 producido por VEB Mikroelektronik. El
código es Z80 en cualquiera de los casos; la serigrafía del integrado no se
ha podido leer.

---

## 3. Arquitectura de memoria y bus

El Z80 tiene un espacio de direcciones de 64 KB y un espacio de E/S
separado de 256 puertos. El 7213 usa solo una pequeña parte:

| Rango | Tamaño | Uso |
|---|---:|---|
| `0000h-07FFh` | 2 KB | BIOS en el 2716_95 |
| `0800h-0FFFh` | 2 KB | No usado / expansión |
| `1000h-17FFh` | 2 KB | RAM: variables, buffer, VRAM |
| `1800h-FFFFh` | — | No usado |

La ROM se selecciona con A11 = 0 (los 2 KB bajos). La RAM se selecciona
con A12 = 1 y A11 = 0 (`1000h-17FFh`). El resto del espacio no está
decodificado o está reservado.

El bus de datos es de 8 bits. El 8275 obtiene los códigos de carácter de la
VRAM mediante DMA o mediante el bus compartido; el Z80 actualiza la VRAM
en los intervalos de retrazo o usando la lógica de filas sucias. El
emulador modela el comportamiento observable, no los ciclos exactos de
arbitraje.

---

## 4. Arquitectura de video

### 4.1 Cadena de video

```
VRAM (códigos de carácter)
   │
   ▼
8275 CRTC
   ├─ timing de línea/cuadro
   ├─ contador de filas y líneas
   ├─ cursor de bloque
   ├─ atributos de campo/carácter
   └─ dirección del generador de caracteres
          │
          ▼
2716_G (chargen)
   ├─ A0-A2: línea del glifo (LC0-LC2)
   ├─ A3-A9: código de carácter (D0-D6)
   └─ A10: banco latino/cirílico (strap 6Eh bit3)
          │
          ▼
Registro de desplazamiento de 8 bits
   │
   ▼
Mezcla de video, sincronismos, nivel de negro
   │
   ├─ Video compuesto
   └─ TTL RGB (si la opción está montada)
          │
          ▼
Monitor CRT 640×240 (60 Hz) o 640×288 (50 Hz)
```

### 4.2 Temporización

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

Las 2 o 4 líneas extra por celda (10 vs 8, 12 vs 8) son separación
vertical entre glifos. El glifo solo ocupa 8 líneas; las restantes quedan
en blanco.

### 4.3 El 8275 y el generador de caracteres

El 8275 es un CRTC que genera la dirección del carácter y la línea del
glifo. El 2716_G se direcciona así:

| Línea del 2716_G | Fuente | Función |
|---|---|---|
| A0-A2 | LC0-LC2 del 8275 | Fila 0-7 del glifo |
| A3-A9 | D0-D6 del código de carácter | 128 glifos por banco |
| A10 | Strap `6Eh` bit 3 | Banco 0 (latino) / banco 1 (cirílico) |

El 8275 tiene 4 bits de contador de línea (LC0-LC3). El generador de
caracteres solo usa 3 bits (8 filas). LC3 se usa, con lógica externa, para
blanquear las líneas 8-11 de la celda; no se usa para seleccionar el banco.
Esta es una inferencia coherente con el tamaño del 2716 y con el hecho de
que el BIOS nunca escribe el bit de banco en el 8275.

---

## 5. Arquitectura de teclado

```
Matriz de teclas
   │  (filas/columnas)
   ▼
8279
   ├─ scan automático
   ├─ debounce
   ├─ FIFO de 8 teclas
   ├─ Shift (D6) y Ctrl (D7)
   └─ IRQ al Z80
          │
          ▼
BIOS: KBD_IRQ (020Dh)
   ├─ lee 74h (código + modificadores)
   ├─ selecciona tabla latina/cirílica
   ├─ aplica Shift/Caps Lock/Ctrl
   ├─ traduce a carácter
   └─ envía a la UART (5Ch)
```

El 8279 también tiene una sección de display de 7 segmentos, pero el 7213
no la usa: no hay display de LEDs en el panel. El 8279 se usa solo como
controlador de teclado.

Caps Lock no pasa por el 8279: es un interruptor separado que el BIOS lee
en el bit 2 del puerto de estado `6Ch` (activo en bajo). Shift y Ctrl sí
entran al 8279 y se codifican en los bits D6/D7 del código de tecla.

La placa del teclado conserva 18 posiciones adicionales en una matriz 4×4
más dos posiciones debajo, pero en la variante fotografiada **no están
pobladas** y la carcasa las cubre. No son teclas ocultas: son una
previsión de expansión de una variante superior. El 8279 puede escanear
hasta 8×8, pero el bloque visible ya ocupa los 64 códigos de la tabla del
BIOS, de modo que esta ROM no soporta las 18 posiciones.

El teclado se conecta con un cable plano y conector IDC azul (franja roja
= pin 1). El número exacto de pines está pendiente de medición; el extremo
del teclado va soldado directamente a la placa, que lleva la marca
`IMP-3`.

![Placa del teclado sin caja: posiciones de expansión vacías](fotos/teclado_reducido_pcb.jpg)

---

## 6. Arquitectura serie y paralela

### 6.1 Serie S2 (8251)

```
Z80 ── 8251 ── line drivers/receivers ── S2 ── host
        │
        ├─ 5Ch: datos TX/RX
        └─ 5Dh: control/estado
```

El 8251 se programa con:

* modo `4Eh` (8N1) si el strap de 8 bits está activo;
* modo `5Ah` (7E1) o `7Ah` (7O1) si no;
* comando `17h` (habilitar TX/RX, limpiar errores).

El BIOS usa XON/XOFF para control de flujo. La interfaz física S2 puede
incluir line drivers RS-232 o lazo de corriente; el BIOS solo ve los
niveles TTL del 8251.

### 6.2 Paralelo: impresora e IRPR (8255)

```
Z80 ── 8255 ── conector paralelo ── impresora
        │
        ├─ PA (6Ch): estado del terminal
        ├─ PB (6Dh): datos a impresora
        ├─ PC (6Eh): handshake de impresora y strap
        └─ control (6Fh): modo y BSR
```

El 8255 es el candidato natural para la impresora y el IRPR. La ROM usa:

* **PA** como entrada de estado: IRQ de video, UART y teclado, straps de
  UART, Caps Lock, listo local.
* **PB** como salida de datos a la impresora, en modo 1.
* **PC** como handshake del grupo B (PC0 `/OBF`, PC1 `/ACK`, PC2 `INTR`),
  PC3 como strap de variante y PC4-PC7 como salidas de función no
  confirmada.
* **Control** con la palabra `95h` y comandos BSR.

La palabra `95h` se decodifica como:

```
95h = 1001 0101b
      ││││ ││││
      ││││ ││└┴─ grupo B: modo 1, PB salida, PC0-PC2 handshake
      ││││ │└──── grupo B modo 1
      ││││ └───── PC3 entrada
      │││└─────── grupo A: PC4-PC7 salida
      ││└──────── PA entrada
      │└───────── grupo A modo 0
      └────────── modo set
```

Los comandos BSR (`03h, 0Dh, 05h, 09h, 08h, 0Fh`) siguen el formato
estándar del 8255: `D3-D1` = pin, `D0` = set/reset.

| Comando | Binario | Pin | Efecto |
|---:|---|---:|---|
| `03h` | 0000 0011 | PC1 | Set PC1 |
| `0Dh` | 0000 1101 | PC6 | Set PC6 |
| `05h` | 0000 0101 | PC2 | Set PC2 / INTE B |
| `09h` | 0000 1001 | PC4 | Set PC4 |
| `08h` | 0000 1000 | PC4 | Reset PC4 |
| `0Fh` | 0000 1111 | PC7 | Set PC7 |

En modo 1, el BSR sobre PC2 actúa sobre el flip-flop `INTE B`, no sobre el
pin `INTR`. El firmware lo ejecuta en `PRN_READY` cuando la impresora no
responde, pero no instala un manejador de esa interrupción.

La función física de PC4, PC6 y PC7 no está confirmada. El firmware las
conmuta en el relleno de video, en la inicialización, en la campana y en
el error de RAM, pero no hay evidencia de que controlen los LEDs del
panel.

### 6.3 ¿Usa el 7213 un 8255 para la impresora y el IRPR?

**Sí, es muy probable.** Las razones son:

1. El BIOS escribe en cuatro puertos consecutivos `6Ch-6Fh`, exactamente
   el mapa típico de un 8255 (PA, PB, PC, control).
2. La secuencia de inicialización `95h, 03h, 0Dh, 05h, 09h, 08h, 0Fh`
   coincide con una palabra de modo del 8255 y comandos BSR.
3. El puerto A devuelve un byte de estado con bits de IRQ y straps, algo
   natural para un 8255 en modo 0 con PA como entrada.
4. El puerto B se usa para enviar datos a la impresora (`6Dh`), y el
   puerto C se sondea como "listo" (`6Eh` bit 0).
5. El 8255 es el chip estándar de la familia KR580 para interfaces
   paralelas y era común en los terminales soviéticos.

Lo que **no** se puede confirmar solo con la ROM es si el IRPR comparte
físicamente el mismo 8255 o si tiene un conector y buffers separados. El
BIOS solo implementa la salida a impresora; no hay un protocolo IRPR
visible. Es posible que:

* el IRPR use el mismo PB/PC con otro conector y lógica de selección;
* el IRPR se implemente en un módulo externo o en otra revisión de ROM;
* el 8255 se dedique solo a la impresora y el IRPR use otro circuito.

La hipótesis del 8255 compartido es la más económica y la que mejor encaja
con el diseño de la familia.

---

## 7. Panel frontal, LEDs y alimentación

Las fotos muestran dos LEDs rojos en el panel superior, con rótulos
bilingües:

* **ALARM / ВНИМАНИЕ** — alarma.
* **ENLACE / СВЯЗЬ** — enlace.

El firmware del 7213 **no documenta** qué salida los controla. Los
candidatos del 8255 son PC4, PC6 y PC7, pero no hay una correspondencia
demostrada:

* PC7 se pone a 1 (`0Fh`) en la campana y en el error de RAM, y el
  temporizador lo alterna.
* PC6 se pone a 1 (`0Dh`) durante la inicialización.
* PC4 se pone a 1 (`09h`) durante el relleno de video y a 0 (`08h`) al
  terminar.

Ninguno de esos usos coincide de forma limpia con "alarma" o "enlace".
Los LEDs podrían estar cableados a otras señales (alimentación, estado de
la UART, un conector externo) o a lógica que el BIOS no controla. La
polaridad y el cableado exactos **no están confirmados**.

![LEDs ALARM/ВНИМАНИЕ y ENLACE/СВЯЗЬ](fotos/leds_alarm_enlace.png)

En la foto de la caja ambos LEDs aparecen encendidos; eso solo indica que el ejemplar estaba alimentado, no qué señal los gobierna.

La alimentación histórica de la familia es 110/220 V, 50/60 Hz, con un consumo del orden de 200 W para la CID 702. El 7213, más pequeño, debería consumir menos, pero no hay una medida del ejemplar. El monitor es un CRT de unos 30 cm (12 pulgadas), probablemente similar al 30LK10I soviético usado en la 7220.

### 7.1 Vista de la placa del prototipo

La foto del interior es una **vista desde atrás**: la parte de la placa más alejada del objetivo es el frente del terminal y la más cercana es la parte trasera. El lado derecho de la foto corresponde al **lado izquierdo del terminal**, donde está la fuente de alimentación.

![Interior de la CID-7205 colorizado a partir de la foto original en blanco y negro](fotos/interior_colorizado.jpg)

| N.º | Elemento | Certeza |
|---:|---|---|
| 1 | Conector del teclado (borde blanco y cinta plana) | Confirmado |
| 2 | Conector de pruebas y diagnóstico (interno, no accesible) | Confirmado |
| 3 | EPROM 2716 con ventana: generador de caracteres | Confirmado |
| 4 | EPROM 2716 con ventana: ROM principal (BIOS) | Confirmado |
| 5 | Controlador de teclado (8279) | Probable |
| 6 | CPU Z80 o clon (U880 / KR1858VM1) | Probable |
| 7 | Integrado auxiliar de E/S | Hipótesis |
| 8 | CRTC (8275), entre las dos EPROM | Probable |
| 9 | PPI (8255), a la derecha de la ROM | Probable |
| 10 | UART (8251), a la derecha del PPI | Probable |
| 11 | Banco de RAM (integrados de 16 pines) | Probable |
| 12 | Transformador de la fuente | Confirmado |
| 13 | Disipadores de los transistores de potencia | Confirmado |
| 14 | Bocina / altavoz | Confirmado |
| 16 | Salida serie (DB-25) | Confirmado |
| 17 | Salida paralelo | Confirmado |
| 18 | Salida de video analógico (coaxial) | Confirmado |
| 19 | Cable de alimentación | Confirmado |

La asignación de los chips 5 a 11 se basa en la posición, el encapsulado y la función que exige el BIOS; solo las dos EPROM, los conectores y los componentes de alimentación están confirmados visualmente. No se reconstruye un plano de planta de la placa: la foto anotada es la referencia.

---

## 8. Resumen de la arquitectura

La 7213 es una terminal "inteligente" de bajo costo:

* **CPU Z80 o clon** (U880 / KR1858VM1) con 2 KB de BIOS y 2 KB de RAM.
* **Video de caracteres** con 8275 + 2716_G, 80×24, 640×240/288.
* **Teclado matricial** con 8279, Shift/Ctrl, Caps Lock separado.
* **Serie S2** con 8251 y control de flujo XON/XOFF.
* **Paralelo** con 8255 para impresora/IRPR.
* **Variante latina/cirílica** seleccionable por un solo strap, con
  adaptación de 60/50 Hz para exportación.

La arquitectura es coherente con la de la familia CID 702/7220, pero reducida: un solo chip de fuente, un solo banco de RAM, un cursor de bloque y un teclado sin el bloque numérico completo. La placa del teclado conserva las posiciones de expansión, pero la unidad fotografiada no las puebla y el BIOS de 2 KB no las soporta.
