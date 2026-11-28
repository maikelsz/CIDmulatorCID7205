# 09 — Tablas y anexos

Este documento reúne los datos que se consultan con más frecuencia: sumas
de verificación, mapas de memoria y de puertos, variables, tablas crudas
de la ROM, parámetros del 8275, índice de rutinas, referencias y glosario.
Las explicaciones largas están en los documentos `01` a `08`; aquí se
repite solo lo necesario para verificar o programar.

---

## 1. Binarios y sumas de verificación

| Archivo | Tamaño | Función | CRC32 |
|---|---:|---|---|
| `2716_95.BIN` | 2048 | BIOS / firmware del Z80, `0000h-07FFh` | `55736AD5` |
| `2716_G.BIN` | 2048 | Generador de caracteres, dos bancos de 1 KB | `28ED9EBC` |

| Archivo | MD5 | SHA-1 | SHA-256 |
|---|---|---|---|
| `2716_95.BIN` | `0a3e1652053fd14e74abcce842bd00e6` | `b77f720f1b64b208dd6a5d4f9c9521d1284028e9` | `ce1382dc094bf919577dd7e21803be1b4de0961bf392e35113f8a004832cf04e` |
| `2716_G.BIN` | `41195e7327b5d82c736e65c339ec39b2` | `f561136962a06a5dcb5a0436931d29e940155d24` | `d7716f2f05bfda31c5888f902521217655f7042aeee679a7db77c0e6b778e4b8` |

El generador se divide en dos mitades de 1 KB:

| Rango en `2716_G.BIN` | Banco | Contenido |
|---|---|---|
| `000h-3FFh` | 0 | Latino / ASCII, 128 glifos de 8 bytes |
| `400h-7FFh` | 1 | Cirílico KOI-7 N2, 128 glifos de 8 bytes |

---

## 2. Mapa de memoria

| Rango | Tamaño | Uso | Certeza |
|---|---:|---|---|
| `0000h-07FFh` | 2 KB | BIOS en la EPROM `2716_95` | Confirmado |
| `0800h-0FFFh` | 2 KB | No usado por este BIOS; posible expansión | Muy probable |
| `1000h-17FFh` | 2 KB | RAM: variables, buffer de teclado, pila y VRAM | Confirmado |
| `1800h-FFFFh` | — | No usado / no decodificado | Muy probable |

### 2.1 RAM baja (`1000h-107Fh`)

| Rango | Bytes | Contenido |
|---|---:|---|
| `1000h-1017h` | 24 | Tabla de punteros de fila |
| `1018h` | 1 | No usado |
| `1019h` | 1 | `VID_ROW_IDX` |
| `101Ah` | 1 | `XOFF_SENT` |
| `101Bh-101Ch` | 2 | `KB_WR_PTR` |
| `101Dh-101Eh` | 2 | `KB_RD_PTR` |
| `101Fh` | 1 | `UART_HIGHBIT` |
| `1020h-1033h` | 20 | Variables de estado (véase §4) |
| `1034h-1066h` | 51 | `KB_BUF` |
| `1067h-107Fh` | 25 | Zona libre; la pila crece desde `1080h` |

### 2.2 VRAM (`1080h-17FFh`)

1920 bytes = 24 filas × 80 columnas. La fila `n` no está en una dirección
fija: el puntero `ROW_PTR[n]` de `1000h+n` indica su base.

```
dirección_base(fila n) = 1000h + ((ROW_PTR[n] & 7Fh) << 4)
```

* Bits 6-0: dirección en unidades de 16 bytes.
* Bit 7: indicador de fila sucia (1 = hay que rellenarla).
* Valor inicial: `ROW_PTR[n] = 88h + 5n` (con bit 7 puesto).
* La fila 23 inicial ocupa `17B0h-17FFh`; las filas se reordenan al hacer
  scroll.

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
| `6Eh` | 8255 | lectura/escritura | Puerto C: handshake, strap de variante y salidas |
| `6Fh` | 8255 | escritura | Control del 8255 (modo y BSR) |
| `74h` | 8279 | lectura | Datos/FIFO del teclado |
| `75h` | 8279 | lectura/escritura | Estado/comando del teclado |
| `7Bh` | — | escritura | Salida local/auxiliar (función exacta sin confirmar) |

### 3.1 8255: palabra de modo `95h`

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

### 3.2 8255: comandos BSR

Formato estándar: `D7=0`, `D6-D4=0`, `D3-D1` = pin (0-7), `D0` = 1 set /
0 reset.

| Comando | Pin | Efecto | Uso en el BIOS |
|---:|---:|---|---|
| `03h` | PC1 | Set PC1 | Inicialización |
| `0Dh` | PC6 | Set PC6 | Inicialización |
| `05h` | PC2 | Set PC2 / `INTE B` | Habilitación de la interrupción de impresora |
| `09h` | PC4 | Set PC4 | Inicio del relleno de video |
| `08h` | PC4 | Reset PC4 | Fin del relleno de video |
| `0Fh` | PC7 | Set PC7 | Campana / error de RAM |

### 3.3 8255: puerto A (`6Ch`)

| Bit | Señal | Polaridad / uso |
|---:|---|---|
| 7 | IRQ de video | 1 = interrupción pendiente |
| 6 | IRQ de UART | 1 = dato recibido |
| 5 | IRQ de teclado | 1 = tecla disponible |
| 4 | No usado | — |
| 3 | Strap UART bit 7 | 1 = dejar bit 7 limpio; 0 = forzar marca |
| 2 | Caps Lock | Activo en bajo: 0 = ON |
| 1 | Listo local | Activo en bajo: 0 = listo |
| 0 | Strap UART 8 bits | 1 = 8 bits; 0 = 7 bits |

### 3.4 8255: puerto C (`6Eh`)

| Bit | Dirección | Función en modo 1 | Uso en el BIOS |
|---:|---|---|---|
| 0 | salida | `/OBF` (activo en bajo) | 1 = impresora lista |
| 1 | entrada | `/ACK` (activo en bajo) | No consultado |
| 2 | salida | `INTR`; el BSR controla `INTE B` | BSR `05h` habilita `INTE B` |
| 3 | entrada | PC3 | Strap de variante: 0 = latino/60 Hz, 1 = cirílico/50 Hz |
| 4 | salida | PC4 | BSR `09h`/`08h` durante el relleno de video |
| 5 | salida | PC5 | No usado |
| 6 | salida | PC6 | BSR `0Dh` en la inicialización; función física no confirmada |
| 7 | salida | PC7 | BSR `0Fh` en la campana y el error de RAM; el temporizador lo alterna |

### 3.5 8251: modos

| Modo | Formato | Strap `6Ch` |
|---|---|---|
| `4Eh` | 8 bits, sin paridad, 1 bit de parada (8N1) | bit 0 = 1, bit 3 = 1 |
| `5Ah` | 7 bits, paridad par, 1 bit de parada (7E1) | bit 0 = 0, bit 3 = 1 |
| `7Ah` | 7 bits, paridad impar, 1 bit de parada (7O1) | bit 0 = 0, bit 3 = 0 |

### 3.6 8279: inicialización

| Comando | Función |
|---:|---|
| `02h` | Modo de entrada / exploración |
| `34h` | Divisor de reloj (20) |
| `40h` | Lectura de FIFO |
| `E0h` | Fin de interrupción |

---

## 4. Variables de RAM

| Dirección | Nombre | Uso |
|---:|---|---|
| `1019h` | `VID_ROW_IDX` | Fila que atenderá la próxima IRQ de video |
| `101Ah` | `XOFF_SENT` | 1 = se envió XOFF |
| `101Bh` | `KB_WR_PTR` | Puntero de escritura del buffer |
| `101Dh` | `KB_RD_PTR` | Puntero de lectura del buffer |
| `101Fh` | `UART_HIGHBIT` | Strap de bit 7 de la UART |
| `1020h` | `CURSOR_ROW` | Fila lógica del cursor (0-23) |
| `1021h` | `CURSOR_COL` | Columna lógica del cursor (0-79) |
| `1022h` | `SCROLL_PENDING` | Scroll pendiente |
| `1023h` | `ESC_PENDING` | Secuencia ESC en curso |
| `1024h` | `CURSOR_TMP` | Fila/columna temporal |
| `1025h` | `PAGE_MODE` | Modo página |
| `1026h` | `KEY_LATCH` | Segunda tecla o código pendiente |
| `1027h` | `PRINT_FLAG` | Impresión en curso |
| `1028h` | `ROW_DIRTY` | Fila sucia |
| `1029h` | `XOFF_RCVD` | XOFF recibido del host |
| `102Ah` | `AUX_MODE` | Modo auxiliar |
| `102Bh` | `AUTO_PRINT` | Impresión automática |
| `102Dh` | `PRINT_TARGET` | Destino de impresión |
| `102Eh` | `GRAPH_MODE` | Modo gráfico |
| `102Fh` | `LOCAL_MODE` | Modo local |
| `1030h` | `BLINK_TIMER` | Contador de parpadeo |
| `1031h` | `BLINK_ENABLE` | Habilitación de parpadeo |
| `1032h` | `PRINT_SCREEN_REQ` | Solicitud de print screen |
| `1033h` | `KB_COUNT` | Caracteres en el buffer |

`102Ch` no se usa. El buffer `KB_BUF` va de `1034h` a `1066h` (51 bytes).

---

## 5. Tablas de la ROM

### 5.1 Tabla de teclado cirílica (`KB_CYR`, `077Ah`, 60 bytes)

```
077A: 1B 09 3B 00 50 51 52 20 00 6A 66 71 31 63 79 7E
078A: 32 75 77 73 33 6B 61 6D 34 65 70 69 35 6E 72 74
079A: 36 67 6F 78 37 7B 6C 62 38 7D 64 60 39 7A 76
07AA: 2C 30 68 7C 2F 2D 3A 2E 5F 08 0A 0D 7F
```

### 5.2 Tabla de teclado latina (`KB_LAT`, `07B6h`, 64 bytes)

```
07B6: 1B 09 31 00 50 51 52 20 00 71 61 7A 32 77 73 78
07C6: 33 65 64 63 34 72 66 76 35 74 67 62 36 79 68 6E
07D6: 37 75 6A 6D 38 69 6B 2C 39 6F 6C 2E 30 70 3B 2F
07E6: 2D 60 3A 7C 7E 7B 7D 5F 08 0A 0D 7F 41 42 44 43
```

La tabla cirílica tiene 60 entradas (0-59). Los códigos 60-63 se desvían
antes a `SPECIAL_KEY` para las flechas y usan siempre la tabla latina.
La tabla decodificada tecla por tecla está en `05_teclado.md`, §4.

### 5.3 Paradas de tabulador (`TAB_STOPS`, `0603h`, 9 bytes)

```
0603: 08 10 18 20 28 30 38 40 48
```

Columnas 8, 16, 24, 32, 40, 48, 56, 64 y 72.

### 5.4 Tabla de códigos de control (`CTRL_TABLE`, `0738h`, 7 palabras)

Cubre los códigos `07h-0Dh`; el índice es `código - 7`.

| Código | Destino | Rutina | Efecto |
|---:|---:|---|---|
| `07h` | `062Bh` | `BELL` | Campana |
| `08h` | `040Eh` | `CURSOR_LEFT` | Cursor a la izquierda |
| `09h` | `05E5h` | `TAB` | Tabulador |
| `0Ah` | `060Ch` | `LINE_FEED` | Salto de línea |
| `0Bh` | `00D3h` | `MAIN` | Nada (VT) |
| `0Ch` | `00D3h` | `MAIN` | Nada (FF) |
| `0Dh` | `00C1h` | `INIT_CURSOR` | Columna 0 (CR) |

`DLE` (`10h`) y `ESC` (`1Bh`) se atienden antes, en `CONTROL`, y no pasan
por esta tabla.

### 5.5 Tabla ESC (`ESC_TABLE`, `0746h`, 26 palabras)

| Ranura | Letra | Destino | Rutina | Efecto |
|---:|---|---:|---|---|
| 0 | A | `03F2h` | `CURSOR_UP` | Cursor arriba |
| 1 | B | `03FEh` | `CURSOR_DOWN` | Cursor abajo |
| 2 | C | `01B0h` | cola de `PUT_VRAM` | Cursor a la derecha |
| 3 | D | `040Eh` | `CURSOR_LEFT` | Cursor a la izquierda |
| 4 | E | `05C7h` | `CLEAR_SCREEN` | Borra la pantalla |
| 5 | F | `0415h` | `ALT_ON` | Activa modo gráfico |
| 6 | G | `0414h` | `ALT_OFF` | Desactiva modo gráfico |
| 7 | H | `041Bh` | `HOME` | Cursor a 0,0 |
| 8 | I | `0428h` | `REVERSE_INDEX` | Índice inverso |
| 9 | J | `0440h` | `ERASE_EOS` | Borra hasta el final de pantalla |
| 10 | K | `043Ah` | `ERASE_LINE` | Borra la línea desde el cursor |
| 11 | L | `0446h` | `PRINT_LINE` | Imprime la línea actual |
| 12 | M | `044Fh` | `AUX_ON` | Activa modo auxiliar |
| 13 | N | `00D3h` | `MAIN` | Nada |
| 14 | O | `0518h` | `ESC_O` | Dirección de cursor |
| 15 | P | `0543h` | `IDENT` | Identificación |
| 16 | Q | `05C1h` | `PAGE_OFF2` | Activa modo página (nombre invertido) |
| 17 | R | `05C0h` | `PAGE_OFF` | Desactiva modo página |
| 18 | S | `055Ch` | `PRINT_SCREEN` | Imprime la pantalla |
| 19 | T | `05D8h` | `AUTO_ON` | Activa auto impresión |
| 20 | U | `05D4h` | `AUTO_OFF` | Desactiva auto impresión |
| 21 | V | `00D3h` | `MAIN` | Nada |
| 22 | W | `05C7h` | `CLEAR_SCREEN` | Borra la pantalla |
| 23 | X | `00ACh` | reset suave | Reinicia el terminal |
| 24 | Y | `05CEh` | `BLINK_OFF2` | Activa parpadeo (nombre invertido) |
| 25 | Z | `05CDh` | `BLINK_OFF` | Desactiva parpadeo |

### 5.6 Comandos ESC efectivos

El parser resta `41h` a la letra y aplica esta aritmética:

* `A-L` (índices 0-11): van directos a la tabla.
* `M-U` (índices 12-20): se descartan.
* `V-Z` (índices 21-25): se les resta `15h` y se les suma `0Bh`; caen en
  las ranuras 11-15.
* `[ \ ] ^ _ `` ` `` (índices 26-31): caen en las ranuras 16-21.
* `a-d` (índices 32-35): caen en las ranuras 22-25.
* `e` y siguientes: se descartan.

| Comando | Ranura | Efecto real |
|---|---:|---|
| `ESC A` | 0 | Cursor arriba |
| `ESC B` | 1 | Cursor abajo |
| `ESC C` | 2 | Cursor a la derecha |
| `ESC D` | 3 | Cursor a la izquierda |
| `ESC E` | 4 | Borra pantalla |
| `ESC F` | 5 | Modo gráfico on |
| `ESC G` | 6 | Modo gráfico off |
| `ESC H` | 7 | Home |
| `ESC I` | 8 | Índice inverso |
| `ESC J` | 9 | Borra hasta el final de pantalla |
| `ESC K` | 10 | Borra línea desde el cursor |
| `ESC L` | 11 | Imprime línea |
| `ESC M` | — | Ignorado |
| `ESC N` | — | Ignorado |
| `ESC O` | — | Ignorado |
| `ESC P` | — | Ignorado (PF1 no hace nada) |
| `ESC Q` | — | Ignorado (PF2 no hace nada) |
| `ESC R` | — | Ignorado (PF3 no hace nada) |
| `ESC S` | — | Ignorado |
| `ESC T` | — | Ignorado |
| `ESC U` | — | Ignorado |
| `ESC V` | 11 | Imprime línea |
| `ESC W` | 12 | Activa modo auxiliar |
| `ESC X` | 13 | Nada en modo normal; sale del modo auxiliar |
| `ESC Y` | 14 | Dirección de cursor |
| `ESC Z` | 15 | Identificación |
| `ESC [` | 16 | Activa modo página (`PAGE_MODE=0Ch`) |
| `ESC \` | 17 | Desactiva modo página |
| `ESC ]` | 18 | Imprime pantalla |
| `ESC ^` | 19 | Activa auto impresión |
| `ESC _` | 20 | Desactiva auto impresión |
| ``ESC ` `` | 21 | Nada |
| `ESC a` | 22 | Borra pantalla |
| `ESC b` | 23 | Reset suave |
| `ESC c` | 24 | Activa parpadeo (`BLINK_ENABLE=0Ch`) |
| `ESC d` | 25 | Desactiva parpadeo |
| `ESC e`+ | — | Ignorado |

`ESC Y` envía dos bytes con offset `20h`: `ESC Y <20h+fila> <20h+columna>`.
`ESC Z` responde `ESC / L` si la impresora está lista y `ESC / K` si no.

---

## 6. Parámetros del 8275

El BIOS escribe cuatro parámetros en `3Ch` después del comando `E0h`
(Preset Counters):

| Parámetro | Valor | Decodificación |
|---:|---:|---|
| 1 | `4Fh` | 80 caracteres por fila (`4Fh + 1`) |
| 2 | `57h` | 24 filas (`57h + 1`), 2 líneas de retrazo vertical |
| 3 | `79h` / `7Bh` | 10 / 12 líneas por fila; subrayado en la línea 7 |
| 4 | `4Ah` | 10 caracteres de retrazo horizontal, cursor de bloque inverso parpadeante, atributos no transparentes |

| Variante | Parámetro 3 | Líneas/fila | Líneas totales | Cuadro | Trama |
|---|---:|---:|---:|---:|---:|
| Latina | `79h` | 10 | 260 | 60 Hz | 640×240 |
| Cirílica | `7Bh` | 12 | 312 | 50 Hz | 640×288 |

Relojes: 1,404 MHz de carácter, 11,232 MHz de punto, 15,6 kHz de línea.
La ambigüedad del HRTC (`4Ah` → 22 cuentas) está en `04`, §3.1.

---

## 7. Generador de caracteres

* Dos bancos de 128 glifos × 8 bytes = 1 KB por banco.
* Glifo de 8×8; área activa 5×7 para alfanuméricos.
* Banco 0: latino/ASCII. `24h` es `¤`, no `$`.
* Banco 1: cirílico KOI-7 N2. 32 letras, sin `Ё`, con `Ъ`.
* `7Fh` se dibuja como caja/relleno, no como `ъ`.
* Mayúsculas `А` y `Б` ausentes: `41h` = `Э`, `42h` = `З`; `5Ah` y
  `5Ch` duplican `З` y `Э`.
* Selección de banco: `6Eh` bit 3 (8255 PC3). El 8275 no cambia de banco.
* El hardware real muestra un solo banco; la demo **Conjuntos** del
  emulador usa `row_banks` para mostrar los dos a la vez.

La tabla completa de códigos y glifos está en `04_video_y_caracteres.md`,
§6 y §7.

---

## 8. Rutinas principales

| Dirección | Nombre | Función |
|---:|---|---|
| `0000h` | `RESET` | Arranque |
| `0013h` | `CRTC_INIT` | Programa el 8275 |
| `0038h` | `IRQ` | Vector `RST 38h` |
| `0049h` | `INIT_CONT` | Limpieza y prueba de RAM |
| `0069h` | `INIT_MEM` | Inicialización de memoria y variables |
| `007Ah` | `KBD_INIT` | Programa el 8279 |
| `008Ah` | `UART_INIT` | Programa el 8251 |
| `00ABh` | `ROW_TABLE_INIT` | Tabla de punteros de fila |
| `00C1h` | `INIT_CURSOR` | Cursor a columna 0 |
| `00C5h` | `SET_CURSOR` | Envía el cursor al 8275 |
| `00D3h` | `MAIN` | Bucle principal |
| `0106h` | `GET_KEY` | Extrae una tecla del buffer |
| `012Eh` | `CONTROL` | Códigos de control |
| `014Ch` | `CHECK_ESC` | Detecta ESC |
| `0157h` | `CTRL_DISPATCH` | Tabla de control |
| `0167h` | `ESC_OR_CHAR` | ESC o carácter normal |
| `019Dh` | `PUT_CHAR` | Escribe en VRAM o impresora |
| `01ACh` | `PUT_VRAM` | Escribe en VRAM y avanza columna |
| `01BDh` | `ESC_PENDING` | Estado ESC |
| `01CAh` | `ESC_LETTER` | Parser de letras ESC |
| `01E1h` | `ESC_TABLE_LOOKUP` | Búsqueda en `0746h` |
| `01F0h` | `AUX_ESC` | ESC en modo auxiliar |
| `020Dh` | `KBD_IRQ` | Interrupción de teclado |
| `0228h` | `KBD_READ` | Lee el 8279 |
| `023Dh` | `SPECIAL_KEY` | Teclas especiales |
| `024Ch` | `SPECIAL_SEND` | Envía secuencia especial |
| `025Fh` | `KBD_NORMAL` | Tecla normal |
| `0274h` | `KBD_TABLE` | Selecciona tabla |
| `02AFh` | `KBD_MOD` | Modificadores |
| `02CBh` | `KBD_SHIFT` | Shift |
| `02E7h` | `KBD_CTRL` | Ctrl |
| `02E9h` | `KBD_SEND` | Envía el byte |
| `02F2h` | `IRQ_END` | Fin de interrupción |
| `031Dh` | `VIDEO_IRQ` | Interrupción de video |
| `0342h` | `VIDEO_FILL` | Rellena una fila |
| `03A4h` | `UART_IRQ` | Interrupción de UART |
| `03F2h` | `CURSOR_UP` | Cursor arriba |
| `03FEh` | `CURSOR_DOWN` | Cursor abajo |
| `040Eh` | `CURSOR_LEFT` | Cursor izquierda |
| `0414h` | `ALT_OFF` | Modo gráfico off |
| `0415h` | `ALT_ON` | Modo gráfico on |
| `041Bh` | `HOME` | Home |
| `0428h` | `REVERSE_INDEX` | Índice inverso |
| `043Ah` | `ERASE_LINE` | Borra línea |
| `0440h` | `ERASE_EOS` | Borra hasta el final |
| `0446h` | `PRINT_LINE` | Imprime línea |
| `044Fh` | `AUX_ON` | Activa auxiliar |
| `04DFh` | `SCROLL_DOWN` | Scroll hacia abajo |
| `0500h` | `CURSOR_ADDR2` | Dirección de cursor |
| `0518h` | `ESC_O` | Dirección de cursor |
| `0543h` | `IDENT` | Identificación |
| `055Ch` | `PRINT_SCREEN` | Imprime pantalla |
| `05B2h` | `PRN_OUT` | Salida a impresora |
| `05C0h` | `PAGE_OFF` | Desactiva página |
| `05C1h` | `PAGE_OFF2` | Activa página |
| `05C7h` | `CLEAR_SCREEN` | Borra pantalla |
| `05CDh` | `BLINK_OFF` | Desactiva parpadeo |
| `05CEh` | `BLINK_OFF2` | Activa parpadeo |
| `05D4h` | `AUTO_OFF` | Auto impresión off |
| `05D8h` | `AUTO_ON` | Auto impresión on |
| `05E5h` | `TAB` | Tabulador |
| `060Ch` | `LINE_FEED` | Salto de línea |
| `062Bh` | `BELL` | Campana |
| `0635h` | `SCROLL_UP` | Scroll hacia arriba |
| `0647h` | `SET_CRTC_CURSOR` | Cursor del 8275 |
| `0656h` | `GET_CURSOR` | Calcula el puntero de VRAM |
| `0676h` | `CLEAR_VARS` | Limpia variables |
| `0680h` | `RAM_TEST` | Prueba de RAM |
| `0697h` | `UART_TX` | Transmite un byte |
| `06A4h` | `BUF_NEXT` | Avanza el buffer |
| `06AFh` | `UART_TX_CHK` | Comprueba XOFF |
| `06BEh` | `KEY3` | Tecla SCR |
| `06DAh` | `CLEAR_SCREEN2` | Borra pantalla |
| `06E0h` | `ERASE_EOS2` | Borra hasta el final |
| `06FEh` | `AUTO_PRINT` | Auto impresión |
| `0703h` | `PRINT_CUR_LINE` | Imprime línea actual |
| `0715h` | `PRN_READY` | Comprueba impresora |
| `0726h` | `PRN_CHECK` | Prepara impresora |
| `072Eh` | `RAM_ERROR` | Error de RAM |

El listado completo, con cada instrucción y comentario, está en
`../emu_cm7213/2716_95.lst`; los símbolos en
`../emu_cm7213/cm7213_symbols.inc`.

---

## 9. Referencias

### 9.1 Fuentes primarias

* `2716_95.BIN` y `2716_G.BIN`: EPROM originales de la unidad analizada
  (en la raíz del paquete y en `emu_cm7213/`).
* `emu_cm7213/2716_95.lst`: desensamblado anotado del BIOS, generado para
  este trabajo.
* `../emu_cm7213/fuentes/8275_1979.txt` y
  `../emu_cm7213/fuentes/8275_1981.txt`: hojas de datos del Intel 8275 CRT
  Controller, ediciones 1979 y 1981.
* `info.txt`: notas históricas cubanas sobre la CID 702 y la CID 7220
  (incluidas en la carpeta de origen).
* `7220.pdf`: documentación de la CID 7220.
* `SOLIC-34828 - Display alfanumerico empleando el modo de barrido de
  TV.pdf` y `SOLIC-35341 - Generador de caracteres alfanumericoa y
  seudograficos.pdf`: solicitudes de patente cubanas.
* `CID 7305 - facilidades graficas 1_recognized.pdf`: documento sobre las
  facilidades gráficas de la CID 7305.

### 9.2 Fuentes secundarias

* Wikipedia, **ES EVM**:
  <https://en.wikipedia.org/wiki/ES_EVM>.
* Wikipedia, **SM EVM**:
  <https://en.wikipedia.org/wiki/SM_EVM>.
* Hojas de datos clásicas de Intel para el 8251A, el 8255A y el 8279.

### 9.3 Fotografías

* `img/` y `docs/fotos/`: unidad CID-7205, teclado reducido, placa,
  interior, conector y comparación con la CID 7221 y la CID 7300.
* `docs/fotos/interior_etiquetado.png`: vista trasera de la placa con las
  etiquetas corregidas.
* `docs/fotos/interior_colorizado.jpg`: colorización de la foto trasera en
  blanco y negro; se conserva la luminancia original y se toma el croma de
  la referencia. Generada por `colorizar_interior.py`.

---

## 10. Glosario

| Término | Significado |
|---|---|
| **CAME** | Consejo de Ayuda Mutua Económica (COMECON). |
| **SUMMCE** | Nomenclatura cubana del SM EVM (mini-máquinas). |
| **SM EVM** | Sistema de mini-máquinas electrónicas del CAME, compatible con PDP-11. |
| **CID** | Centro de Investigaciones Digitales (La Habana). |
| **ICID** | Instituto Central de Investigaciones Digitales. |
| **CRTC** | Controlador de tubo de rayos catódicos; aquí, el Intel 8275. |
| **VRAM** | Memoria de video, `1080h-17FFh`. |
| **Chargen** | Generador de caracteres; aquí, la EPROM `2716_G`. |
| **Glifo** | Patrón de 8×8 puntos que dibuja un carácter. |
| **Celda** | Espacio de 8×10 u 8×12 líneas que ocupa un carácter en pantalla. |
| **Entrelazado** | Dos campos por cuadro; el emulador duplica las líneas. |
| **KOI-7 N2** | Juego cirílico soviético de 7 bits (GOST 13052-74). |
| **JCUKEN / ЙЦУКЕН** | Distribución del teclado cirílico. |
| **IRPR** | Interfaz paralela de las computadoras SM. |
| **S2** | Interfaz serie de las computadoras SM. |
| **XON/XOFF** | Control de flujo por software (DC1/DC3). |
| **BSR** | Bit Set/Reset del 8255. |
| **DMA** | Acceso directo a memoria; el 8275 lee la VRAM sin la CPU. |
| **Dirty row** | Fila marcada para rellenar en la próxima IRQ de video. |
| **PF1-PF3** | Teclas de función sin rótulo; envían `ESC P/Q/R`, que el parser ignora. |
| **U880** | Clon del Z80 fabricado en la RDA por VEB Mikroelektronik. |

---

## 11. Resumen de certeza

| Elemento | Certeza |
|---|---|
| Tamaño y sumas de los dos binarios | Confirmado |
| Mapa de memoria `0000h-17FFh` | Confirmado por el código |
| Puertos `3Ch/3Dh`, `5Ch/5Dh`, `6Ch-6Fh`, `74h/75h` | Confirmado por la secuencia |
| Variables `1019h-1033h` | Confirmado por el código |
| Tablas de teclado `077Ah` y `07B6h` | Confirmado; volcadas aquí |
| Tabla de control `0738h` | Confirmado |
| Tabla ESC `0746h` y alias efectivos | Confirmado por el parser |
| Parámetros del 8275 | Confirmado; HRTC pendiente |
| Reparto de bancos del generador | Confirmado |
| Anomalías `41h`/`42h` y `7Fh` | Confirmado; causa desconocida |
| Función física de PC4/PC6/PC7 | No confirmada |
| LEDs `ALARM`/`ENLACE` | No confirmados |
| CPU física: Z80, U880 o clon soviético | No confirmada; el código es Z80 |
| Protocolo IRPR | No implementado en este BIOS |
