# Videoterminal CID-7205 / SM-7213 — Manual del Usuario

**Designación de exportación:** SM-7213 (SUMMCE / SM EVM)  
**Fabricante:** Centro de Investigaciones Digitales (CID), La Habana, Cuba  
**Año de lanzamiento:** 1984  
**Desarrollo:** 1981-1982

---

## Nota sobre este documento

> **Este manual es una reconstrucción técnica** basada en:
>
> * La ingeniería inversa de las dos EPROM originales de 2 KB (`2716_95.BIN` y `2716_G.BIN`).
> * Las fotografías del ejemplar conservado (teclado, placa, conectores).
> * La documentación histórica de la familia CID (702, 7220, 7221, 7300).
> * Manuales de referencia de terminales contemporáneos (ADM-3A, VT52, TeleVideo 910, Videoton VDT 52100).
>
> **No es un facsímil del manual original** (que no se ha localizado). Cada afirmación lleva una indicación de certeza:
>
> | Símbolo | Significado |
> |---|---|
> | ✅ | **Confirmado** por el código del BIOS o por las fotografías. |
> | ⚠️ | **Muy probable** por inferencia técnica o documentación indirecta. |
> | ❓ | **Hipótesis** pendiente de verificación con hardware. |
>
> Las correcciones que surjan de nuevas evidencias se incorporarán a futuras revisiones.

---

## Índice

1. [Introducción](#1-introducción)
2. [Seguridad y precauciones](#2-seguridad-y-precauciones)
3. [Instalación y conexión](#3-instalación-y-conexión)
4. [Controles e indicadores](#4-controles-e-indicadores)
5. [Teclado](#5-teclado)
6. [Encendido y puesta en marcha](#6-encendido-y-puesta-en-marcha)
7. [Operación normal](#7-operación-normal)
8. [Comandos y secuencias de control](#8-comandos-y-secuencias-de-control)
9. [Impresora](#9-impresora)
10. [Mantenimiento](#10-mantenimiento)
11. [Diagnóstico de averías](#11-diagnóstico-de-averías)
12. [Especificaciones técnicas](#12-especificaciones-técnicas)
13. [Apéndices](#13-apéndices)
14. [Glosario](#14-glosario)

---

## 1. Introducción

La **videoterminal CID-7205** (designación de exportación **SM-7213**) es una terminal alfanumérica de 80 columnas × 24 filas, diseñada y fabricada en Cuba por el Centro de Investigaciones Digitales (CID) a principios de la década de 1980. Pertenece a la familia **SM EVM** (Sistema de Mini-Máquinas Electrónicas) del CAME y es compatible con computadoras de la serie SM, PDP-11 y otros sistemas con interfaz serie asíncrona.

### 1.1 Características principales

| Característica | Valor |
|---|---|
| Pantalla | 80 caracteres × 24 filas |
| Caracteres por carácter | 8×10 líneas (variante latina, 60 Hz) o 8×12 líneas (variante cirílica, 50 Hz) |
| Glifo activo | 8×8 puntos (5×7 área activa) |
| Juego de caracteres | Latino/ASCII o cirílico KOI-7 N2 (seleccionable por hardware) |
| Teclado | QWERTY o ЙЦУКЕН reducido (64 teclas) + 18 posiciones de expansión vacías |
| Interfaz serie | S2 (RS-232 o lazo de corriente ⚠️), 8N1 / 7E1 / 7O1 |
| Interfaz paralela | Para impresora (centronics-like ⚠️) |
| CPU | Z80 o clon (U880 / KR1858VM1) ❓ |
| RAM | 2 KB (1920 bytes para video) |
| BIOS | 2 KB en EPROM 2716 |

### 1.2 Contenido de la caja

* Terminal CID-7205 con tubo de rayos catódicos integrado.
* Cable de alimentación (según país de destino).
* Cable de interfaz serie S2 (conector hembra ⚠️).
* Cable de interfaz paralela para impresora (conector IDC ⚠️).
* Este manual del usuario.

---

## 2. Seguridad y precauciones

### 2.1 Advertencias generales

* **Alto voltaje:** El tubo de rayos catódicos opera con tensiones de varios kilovoltios. **No abra la carcasa.** Solo personal calificado debe realizar reparaciones.
* **Conexión a tierra:** Conecte la terminal a una toma con puesta a tierra correcta.
* **Ventilación:** No obstruya las rejillas de ventilación de la carcasa.
* **Humedad:** No opere la terminal en ambientes con humedad superior al 80% o con riesgo de condensación.
* **Temperatura:** Rango de operación: 10 °C a 35 °C. Almacenamiento: -10 °C a 50 °C.

### 2.2 Símbolos de seguridad

| Símbolo | Significado |
|---|---|
| ⚡ | Alto voltaje — riesgo de descarga eléctrica |
| ⏚ | Conexión a tierra requerida |
| 📖 | Consulte el manual |

---

## 3. Instalación y conexión

### 3.1 Ubicación

Coloque la terminal sobre una superficie plana y estable, con al menos 10 cm de espacio libre en la parte trasera para los cables y la ventilación.

### 3.2 Conexión del teclado ✅

El teclado se conecta mediante un cable plano con conector IDC azul. La franja roja del cable indica el **pin 1**. El extremo del teclado está soldado directamente a la placa principal (marca `IMP-3`).

> **Nota:** En la variante reducida, el teclado tiene 64 teclas activas. Las 18 posiciones adicionales a la derecha están vacías (carcasa ciega).

### 3.3 Conexión serie al host ✅

La interfaz serie S2 utiliza un conector hembra (tipo ⚠️ pendiente de confirmación: DB-25 o IDC). La asignación de pines es:

| Señal | Dirección | Nota |
|---|---|---|
| TXD | Terminal → Host | Datos transmitidos |
| RXD | Host → Terminal | Datos recibidos |
| GND | — | Tierra común |
| RTS/CTS ⚠️ | — | Control de flujo hardware (no usado por el BIOS) |

**Configuración de fábrica:**

* Velocidad: ⚠️ pendiente de medición (típicamente 9600 o 19200 baudios).
* Modo: 8N1 (8 bits, sin paridad, 1 bit de parada).
* Control de flujo: XON/XOFF.

> **Nota para el emulador:** el adaptador de comunicaciones limita la
> velocidad a **9600 baudios** y permite elegir COM o WebSocket en Python,
> y WebSocket o Web Serial en la web. La velocidad histórica de fábrica
> sigue pendiente de medición; este límite es del adaptador, no una
> afirmación sobre el hardware original.

### 3.4 Conexión de la impresora ✅

La interfaz paralela utiliza un conector IDC de 2×⚠️ pines. La terminal emula un protocolo Centronics simplificado:

| Señal | Dirección | Nota |
|---|---|---|
| D0-D7 | Terminal → Impresora | Datos |
| /STROBE ⚠️ | Terminal → Impresora | Pulso de escritura |
| /ACK ⚠️ | Impresora → Terminal | Reconocimiento |
| BUSY ⚠️ | Impresora → Terminal | Ocupada |
| GND | — | Tierra |

> **Advertencia:** Si la impresora no responde, el BIOS puede quedar bloqueado esperando. Desconecte la impresora y reinicie la terminal si ocurre este problema.

### 3.5 Alimentación ✅

Conecte el cable de alimentación a la toma trasera y luego a la red eléctrica:

* **Cuba / Latinoamérica:** 110 V, 60 Hz.
* **URSS / Europa del Este:** 220 V, 50 Hz.

El strap de variante (bit 3 del puerto `6Eh`) selecciona automáticamente la frecuencia de cuadro (60 Hz o 50 Hz) y el juego de caracteres.

---

## 4. Controles e indicadores

### 4.1 Panel frontal

El panel frontal de la CID-7205 es minimalista. No tiene interruptor de encendido; la terminal se enciende al conectar el cable de alimentación.

| Elemento | Función | Certeza |
|---|---|---|
| Pantalla CRT | Visualización de 80×24 caracteres | ✅ |
| Teclado | Entrada de datos | ✅ |
| LED `ALARM` ⚠️ | Indica error o condición especial | ❓ |
| LED `ENLACE` ⚠️ | En el emulador, se enciende mientras el eco del host simula una computadora conectada; se apaga al desactivarlo | ❓ (función real no confirmada) |

> **Nota:** La función física de los LEDs no está confirmada por el código del BIOS. Pueden ser controlados por las líneas PC4/PC6/PC7 del 8255.

### 4.2 Panel trasero

| Conector | Función |
|---|---|
| Alimentación | Entrada de CA (110/220 V) |
| Serie S2 | Interfaz con el host |
| Paralelo | Impresora |
| Video ⚠️ | Salida de video (solo servicio técnico) |

---

## 5. Teclado

### 5.1 Distribución

El teclado fotografiado es la variante **cirílica ЙЦУКЕН reducida**, con leyendas latinas JCUKEN. Las filas son:

| Fila | Teclas (de izquierda a derecha) |
|---|---|
| 1 (superior) | `AP 2/ESC`, `; +`, `1 !`, `2 "`, `3 #`, `4 ¤`, `5 %`, `6 &`, `7 /`, `8 (`, `9 )`, `0`, `- =`, `ВШ/BS`, `ПЧ/COPY` |
| 2 | `⇥ (TAB)`, `Й/J`, `Ц/C`, `У/U`, `К/K`, `Е/E`, `Н/N`, `Г/G`, `Ш/[`, `Щ/]`, `З/Z`, `Х/H`, `: *`, `↵`, `ЗБ/DEL` |
| 3 | `УС/CTRL`, `ЗМК/LOCK`, `Ф/F`, `Ы/Y`, `В/W`, `А/A`, `П/P`, `Р/R`, `О/O`, `Л/L`, `Д/D`, `Ж/V`, `Э/\`, `. >`, `⇤` |
| 4 | `СБТ/SCR`, `ВР/SHIFT`, `Я/Q`, `Ч/^`, `С/S`, `М/M`, `И/I`, `Т/T`, `Ь/X`, `Б/B`, `Ю/@`, `, <`, `/ ?`, `—`, `СБР/RESET` |
| 5 (inferior) | `PF1`, `PF2`, `PF3`, `Espacio`, `↑`, `↓`, `←`, `→` |

Las cuatro filas principales tienen 15 teclas cada una; la inferior, 8.
En total son 68 teclas visibles. `CTRL`, `LOCK`, `SHIFT` y `RESET` no
forman parte de la matriz explorada; las 64 restantes corresponden una a
una con los códigos 0-63. La tecla `—` es la posición **probable** del
código 55 (`Ъ`/`_`) y `⇤` la posición **hipotética** del código 57
(LF); véase `05_teclado.md`, §8.1.

### 5.2 Teclas especiales

| Tecla | Nombre | Función |
|---|---|---|
| `AP 2/ESC` | Escape | Envía `ESC` (`1Bh`). Prefijo de comandos. |
| `⇥ (TAB)` | Tabulador | Avanza al siguiente tab stop (cada 8 columnas). |
| `ВШ/BS` | Backspace | Retrocede el cursor (no borra). |
| `ПЧ/COPY` | Print Screen | Solicita impresión de la pantalla. |
| `СБТ/SCR` | Scroll/Página | Con `SCROLL_PENDING`: sin Shift = scroll up; con Shift = borra pantalla. |
| `СБР/RESET` | Reset | Reinicia el hardware (equivalente a apagar/encender). |
| `ЗМК/LOCK` | Caps Lock | Conmuta mayúsculas cirílicas. No afecta a las latinas. |
| `УС/CTRL` | Control | Modificador de control (AND 1Fh). |
| `ВР/SHIFT` | Shift | Mayúsculas temporales. |
| `PF1`, `PF2`, `PF3` | Función | Envían `ESC P`, `ESC Q`, `ESC R` (ignorados por el parser ✅). Las teclas no están rotuladas en la foto. |
| Flechas | Cursor | Envían `ESC A` (↑), `ESC B` (↓), `ESC D` (←), `ESC C` (→). |
| `—` | Guion / signo duro | Código 55: produce `_` en latín y `Ъ` en cirílico. El rótulo no coincide con la salida; asignación probable ❓. |
| `⇤` | Cursor izquierda / LF | Código 57: el BIOS produce LF (`0Ah`). La función exacta no está confirmada ❓. |

### 5.3 ¿Existe un modo de tecleo local (offline)?

**No en esta versión del BIOS.** ✅

La terminal es una **terminal tonta dependiente del host**:

* Al pulsar una tecla, el carácter se envía por la UART al host.
* **No se escribe directamente en la VRAM.**
* El carácter aparece en pantalla solo cuando el host lo devuelve (eco).
* Si el host no hace eco, el terminal no muestra lo tecleado.

El **modo local** activado por `DLE` (`10h`) desde el host no es un modo offline: desvía los caracteres recibidos a un puerto externo (`7Bh`) y sale con `LF`. No dibuja en pantalla.

> **Nota para usuarios de emulador:** El emulador `emu_gui.py` incluye una opción de "Eco local (host)" que simula el eco del host para poder usar la terminal sin conectar una computadora real. Esto no es una función del firmware original.

---

## 6. Encendido y puesta en marcha

### 6.1 Secuencia de encendido

1. Verifique que todos los cables estén conectados correctamente.
2. Conecte el cable de alimentación a la red eléctrica.
3. La terminal se enciende automáticamente. No hay interruptor.

### 6.2 Autoprueba al arrancar ✅

El BIOS ejecuta las siguientes rutinas:

1. **Inicialización del 8255:** palabra de modo `95h`, BSR `03h`, `0Dh`, `05h`.
2. **Inicialización del 8275 (CRTC):** parámetros de pantalla (80×24, 10/12 líneas por fila).
3. **Limpieza de RAM:** `1004h-17FFh` con `FFh`.
4. **Prueba de RAM:** patrones `00h`, `FFh`, `AAh`, `55h`. Si falla, parpadeo de pantalla ❓.
5. **Inicialización del 8279 (teclado):** `02h`, `34h`, `40h`, `E0h`.
6. **Inicialización de la UART:** modo según strap (`4Eh`/`5Ah`/`7Ah`), comando `17h`.
7. **Habilitación de interrupciones:** `EI`.
8. **Bucle principal:** espera de caracteres por UART o teclado.

### 6.3 Pantalla inicial

Al arrancar, la pantalla está **vacía** (todos los bytes de VRAM en `FFh`, que se muestran como glifos de caja/relleno). El cursor se posiciona en la fila 0, columna 0.

> **Nota:** El BIOS no muestra un mensaje de bienvenida ni un prompt. El host debe enviar el primer texto.

---

## 7. Operación normal

### 7.1 Recepción de caracteres

La terminal recibe caracteres por la UART (`5Ch`). El tratamiento es:

| Código | Efecto |
|---|---|
| `00h-06h`, `0Eh-1Ah` | Ignorados (excepto en modo gráfico). |
| `07h` (BEL) | Activa el parpadeo de PC7 (campana ⚠️). |
| `08h` (BS) | Cursor a la izquierda (no borra). |
| `09h` (TAB) | Avanza al siguiente tab stop (8, 16, 24, ..., 72). |
| `0Ah` (LF) | Baja una fila; en la fila 23, scroll o página. |
| `0Bh` (VT), `0Ch` (FF) | Ignorados. |
| `0Dh` (CR) | Columna = 0. |
| `10h` (DLE) | Activa modo local (salida a `7Bh`). |
| `11h` (XON) | Reanuda el envío del teclado. |
| `13h` (XOFF) | Pausa el envío del teclado. |
| `1Bh` (ESC) | Prefijo de secuencia de control. |
| `20h-7Eh` | Carácter imprimible: se escribe en VRAM. |
| `7Fh` | Ignorado. |
| `80h-FFh` | Se descarta el bit 7 (se trata como `00h-7Fh`). |

### 7.2 Modo gráfico ✅

Activado por `ESC F`. Desactivado por `ESC G`.

En modo gráfico, los códigos se reinterpretan:

| Código recibido | Código escrito | Glifo resultante |
|---|---|---|
| `5Eh` | `20h` | Espacio |
| `5Fh` | `00h` | Pseudográfico 0 |
| `60h-7Eh` | `01h-1Fh` | Pseudográficos 1-31 |
| `7Fh` | Ignorado | — |

Los pseudográficos `00h-1Fh` incluyen líneas, esquinas, bloques sólidos y símbolos varios.

### 7.3 Cursor

El cursor es un **bloque inverso parpadeante** generado por el 8275. No es un carácter de la VRAM.

| Comando | Efecto |
|---|---|
| `ESC H` | Home (fila 0, columna 0). |
| `ESC Y <fila+20h> <col+20h>` | Posiciona el cursor. |
| `ESC A/B/C/D` | Cursor arriba/abajo/derecha/izquierda. |

---

## 8. Comandos y secuencias de control

### 8.1 Secuencias ESC válidas ✅

| Secuencia | Efecto |
|---|---|
| `ESC A` | Cursor arriba (se detiene en fila 0). |
| `ESC B` | Cursor abajo (se detiene en fila 23). |
| `ESC C` | Cursor derecha (se detiene en columna 79). |
| `ESC D` | Cursor izquierda (se detiene en columna 0). |
| `ESC E` | Borra pantalla y va a home. |
| `ESC F` | Activa modo gráfico. |
| `ESC G` | Desactiva modo gráfico. |
| `ESC H` | Home (fila 0, columna 0). |
| `ESC I` | Reverse index: cursor arriba; en fila 0, inserta línea. |
| `ESC J` | Borra desde el cursor hasta el final de la pantalla. |
| `ESC K` | Borra desde el cursor hasta el final de la línea. |
| `ESC L` | Imprime la línea actual (requiere impresora lista). |
| `ESC V` | Igual que `ESC L` (alias por error del parser ✅). |
| `ESC W` | Activa modo auxiliar de impresora. |
| `ESC X` | No hace nada fuera del modo auxiliar. |
| `ESC Y <fila+20h> <col+20h>` | Posiciona el cursor. |
| `ESC Z` | Identificación: envía `ESC / L` (impresora lista) o `ESC / K` (no lista). |
| `ESC [` | Activa modo página (`PAGE_MODE = 0Ch`). |
| `ESC \` | Desactiva modo página (`PAGE_MODE = 0`). |
| `ESC ]` | Imprime toda la pantalla (24 líneas). |
| `ESC ^` | Activa impresión automática al hacer scroll. |
| `ESC _` | Desactiva impresión automática. |
| `` ESC ` `` | No hace nada. |
| `ESC a` | Borra pantalla y va a home (alias de `ESC E`). |
| `ESC b` | Reset suave: reconstruye punteros, flush UART, home. |
| `ESC c` | Activa parpadeo (`BLINK_ENABLE = 0Ch`). |
| `ESC d` | Desactiva parpadeo (`BLINK_ENABLE = 0`). |
| `ESC M` - `ESC U` | Ignoradas (rango muerto del parser ✅). |
| `ESC e` - `ESC z` | Ignoradas. |

### 8.2 Modo página ✅

Activado por `ESC [`. Desactivado por `ESC \`.

En modo página, cuando el cursor llega a la fila 23 y recibe un `LF`:

1. Se activa `SCROLL_PENDING`.
2. El bucle principal queda esperando.
3. La tecla `СБТ/SCR` permite al operador continuar:
   * Sin Shift: scroll up y limpia `SCROLL_PENDING`.
   * Con Shift: borra la pantalla y limpia `SCROLL_PENDING`.

Este modo permite al host llenar la pantalla y esperar la confirmación del operador antes de continuar.

### 8.3 Identificación ✅

`ESC Z` envía por la UART:

* `ESC / L` si la impresora está lista.
* `ESC / K` si la impresora no está lista.

Ninguna tecla del teclado envía `ESC Z`. Solo el host puede solicitar identificación.

---

## 9. Impresora

### 9.1 Conexión ✅

La impresora se conecta al puerto paralelo (8255, grupo B, modo 1).

| Señal | Dirección | Nota |
|---|---|---|
| D0-D7 | Terminal → Impresora | Datos |
| `/OBF` | Impresora → Terminal | Output Buffer Full (activo en bajo) |
| `/ACK` | Impresora → Terminal | Acknowledge (no consultado por el BIOS ✅) |
| `INTR` | Terminal → Impresora | Interrupt Request (no usado ✅) |

### 9.2 Comandos de impresión ✅

| Comando | Efecto | Requisito |
|---|---|---|
| `ESC L` / `ESC V` | Imprime la línea actual (80 columnas + LF) | Impresora lista |
| `ESC ]` | Imprime toda la pantalla (24 líneas) | Impresora lista |

> **Advertencia:** `PRN_OUT` no tiene tiempo de espera. Si la impresora no responde, el BIOS se bloquea en el bucle. Desconecte la impresora y reinicie la terminal si ocurre este problema.

### 9.3 Impresión automática ✅

Activada por `ESC ^`. Desactivada por `ESC _`.

Cuando está activa, la terminal imprime automáticamente la línea que se desplaza al hacer scroll (solo en modo página = 0).

---

## 10. Mantenimiento

### 10.1 Limpieza

* Apague la terminal y desconecte el cable de alimentación.
* Limpie la pantalla con un paño suave y seco. No use solventes.
* Limpie el teclado con un paño ligeramente humedecido.

### 10.2 Ventilación

* Verifique que las rejillas de ventilación no estén obstruidas.
* No coloque objetos sobre la terminal.

### 10.3 Servicio técnico

Solo personal calificado debe abrir la terminal. El tubo de rayos catódicos mantiene alto voltaje incluso desconectado.

---

## 11. Diagnóstico de averías

| Síntoma | Causa probable | Solución |
|---|---|---|
| No enciende | Sin alimentación | Verifique el cable y la toma. |
| Pantalla en blanco | VRAM vacía o host no envía datos | Verifique la conexión serie. |
| Caracteres incorrectos | Variante latina/cirílica incorrecta | Verifique el strap `6Eh` bit 3. |
| El teclado no envía caracteres | XOFF recibido del host | Espere XON o verifique el host. |
| La impresora no imprime | No está lista o desconectada | Verifique el cable y el estado de la impresora. |
| La terminal se bloquea al imprimir | Impresora no responde | Desconecte la impresora y reinicie. |
| Parpadeo anormal de pantalla | Error de RAM o CRTC ❓ | Servicio técnico. |

---

## 12. Especificaciones técnicas

### 12.1 Video

| Parámetro | Variante latina | Variante cirílica |
|---|---|---|
| Frecuencia de cuadro | 60 Hz | 50 Hz |
| Líneas por fila | 10 | 12 |
| Filas de caracteres | 24 | 24 |
| Caracteres por fila | 80 | 80 |
| Resolución activa | 640×240 | 640×288 |
| Reloj de punto | 11,232 MHz | 11,232 MHz |

### 12.2 Memoria

| Tipo | Tamaño | Direcciones |
|---|---|---|
| BIOS (EPROM 2716) | 2 KB | `0000h-07FFh` |
| RAM total | 2 KB | `1000h-17FFh` |
| VRAM | 1920 bytes | `1080h-17FFh` |
| Variables y buffer | 128 bytes | `1000h-107Fh` |

### 12.3 Interfaz serie

| Parámetro | Valor |
|---|---|
| UART | 8251 o clon |
| Puertos | `5Ch` (datos), `5Dh` (control/estado) |
| Modos | 8N1, 7E1, 7O1 |
| Control de flujo | XON/XOFF |
| Velocidad | ⚠️ Pendiente de medición |

> En el adaptador del emulador, la velocidad máxima es **9600 baudios**. El
> valor histórico de fábrica sigue pendiente de medición; el límite es del
> adaptador, no una afirmación sobre el hardware original.

### 12.4 Interfaz paralela

| Parámetro | Valor |
|---|---|
| PPI | 8255 o clon |
| Puertos | `6Dh` (datos), `6Eh` (estado), `6Fh` (control) |
| Modo | Grupo B, modo 1 |

### 12.5 Teclado

| Parámetro | Valor |
|---|---|
| Controlador | 8279 o clon |
| Puertos | `74h` (datos), `75h` (control) |
| Matriz | 8×8 (64 teclas activas) |
| Expansión | 18 posiciones vacías |

### 12.6 Alimentación

| Parámetro | Valor |
|---|---|
| Tensión | 110 V / 220 V (según destino) |
| Frecuencia | 50 Hz / 60 Hz |
| Consumo | ⚠️ Pendiente de medición |

---

## 13. Apéndices

### 13.1 Códigos de teclado (variante cirílica) ✅

| Código | Hex | Tecla | Salida cirílica |
|---|---|---|---|
| 0 | `1Bh` | `AP 2/ESC` | ESC |
| 1 | `09h` | `⇥ (TAB)` | TAB |
| 2 | `3Bh` | `; +` | `;` |
| 9 | `6Ah` | `Й/J` | `й` |
| 10 | `66h` | `Ф/F` | `ф` |
| 11 | `71h` | `Я/Q` | `я` |
| ... | ... | ... | ... |

(Véase `docs/05_teclado.md` para la tabla completa.)

### 13.2 Mapa de memoria ✅

```
0000h-07FFh  BIOS (EPROM 2716_95)
0800h-0FFFh  No utilizado / chargen (EPROM 2716_G) ⚠️
1000h-107Fh  Variables, buffer de teclado
1080h-17FFh  VRAM (24 filas × 80 columnas)
```

### 13.3 Puertos de E/S ✅

| Puerto | Chip | Función |
|---|---|---|
| `3Ch/3Dh` | 8275 | CRTC (datos/control) |
| `5Ch/5Dh` | 8251 | UART (datos/control) |
| `6Ch-6Fh` | 8255 | PPI (estado/impresora/straps) |
| `74h/75h` | 8279 | Teclado (datos/control) |
| `7Bh` | — | Local output (función ❓) |

---

## 14. Glosario

| Término | Significado |
|---|---|
| **8255** | PPI (Programmable Peripheral Interface). Controla la impresora y lee straps. |
| **8251** | UART (Universal Asynchronous Receiver/Transmitter). Interfaz serie. |
| **8275** | CRTC (Cathode Ray Tube Controller). Genera el video. |
| **8279** | Controlador de teclado y display. Aquí solo se usa como teclado. |
| **BIOS** | Firmware de la terminal (2 KB en EPROM 2716). |
| **CAME** | Consejo de Ayuda Mutua Económica (COMECON). |
| **CID** | Centro de Investigaciones Digitales (La Habana, Cuba). |
| **CRTC** | Controlador de tubo de rayos catódicos. |
| **DLE** | Data Link Escape (`10h`). Activa el modo local. |
| **ESC** | Escape (`1Bh`). Prefijo de secuencias de control. |
| **IRPR** | Interfaz Paralela de las computadoras SM. |
| **JCUKEN** | Transliteración latina del teclado cirílico ЙЦУКЕН. |
| **KOI-7 N2** | Juego de caracteres cirílico soviético (GOST 13052-74). |
| **LF** | Line Feed (`0Ah`). Salto de línea. |
| **PPI** | Programmable Peripheral Interface. |
| **S2** | Interfaz serie de las computadoras SM. |
| **SM EVM** | Sistema de Mini-Máquinas Electrónicas del CAME. |
| **SUMMCE** | Nomenclatura cubana del SM EVM. |
| **UART** | Universal Asynchronous Receiver/Transmitter. |
| **VRAM** | Memoria de video (`1080h-17FFh`). |
| **XON/XOFF** | Control de flujo por software (`11h`/`13h`). |
| **ЙЦУКЕН** | Distribución del teclado cirílico. |

---

## Referencias

* **ADM-3A User's Reference Manual** — Lear Siegler, 1976.
* **DECscope (VT52) User's Manual** — Digital Equipment Corporation, 1977.
* **TeleVideo Model 910 Operator's Manual** — 1981.
* **Videoton VDT 52100 Videoterminal Család** — NJSZT, Hungría.
* **СМ-7203** — Museo Virtual de Computadoras, <https://oldpc.su/pc/sm/sm7203/>.
* **U880** — Clon del Z80 de la RDA, <https://en.wikipedia.org/wiki/U880>.

---

**Fin del manual.**

*Documentación reconstruida a partir de ingeniería inversa y fotografías. Noviembre de 2026.*
