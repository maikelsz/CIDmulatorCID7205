# 08 — Emulación y verificación

Este documento describe el emulador de la CID-7205 / SM-7213 que acompaña
a la documentación, cómo ejecutarlo, qué modela y qué no modela, y cómo se
verificó su comportamiento contra el BIOS real. El emulador no sustituye
a una prueba de hardware: es una herramienta para observar el firmware,
reproducir el protocolo y comprobar hipótesis.

---

## 1. Archivos

| Archivo | Función |
|---|---|
| `./CIDmulatorCID7205py/emu_cm7213.py` | Núcleo del emulador: Z80, memoria, puertos, CRTC, chargen, teclado, UART y 8255. |
| `./CIDmulatorCID7205py/emu_gui.py` | Interfaz Tkinter: pantalla, teclado del PC, entrada de texto, registros, capturas y pestaña **Comunicaciones**. |
| `./CIDmulatorCID7205py/comunicaciones.py` | Transporte COM/WebSocket, protocolo JSON v1, exclusividad y contadores. |
| `./CIDmulatorCID7205py/puente_com.py` | ComBridge COM↔WebSocket y servidor HTML opcional. |
| `./CIDmulatorCID7205py/verificar_emulador.py` | Suite headless de 49 comprobaciones de regresión. |
| `./CIDmulatorCID7205py/probar_comunicaciones.py` | 34 comprobaciones del transporte Python. |
| `./CIDmulatorCID7205py/probar_puente.py` | 6 comprobaciones del ComBridge y del HTML servido. |
| `./CIDmulatorCID7205py/2716_95.BIN` | BIOS original de 2 KB, cargado en `0000h-07FFh`. |
| `./CIDmulatorCID7205py/2716_G.BIN` | Generador de caracteres original de 2 KB, dos bancos de 1 KB. |
| `./CIDmulatorCID7205py/2716_95.lst` | Listado anotado del BIOS; referencia de direcciones. |
| `./CIDmulatorCID7205web/CIDmulatorCID7205_5.html` | Emulador web autocontenido, sin instalación ni recursos externos; añade WebSocket y Web Serial al panel de comunicaciones. |

El emulador busca los dos binarios en el mismo directorio que los scripts.
No modifica los archivos originales. En el paquete, todos estos archivos
están en `emu_cm7213/`; los comandos de las secciones siguientes suponen
ese directorio.

---

## 2. Requisitos y arranque

Requiere **Python 3.8 o superior**, el paquete `z80` (máquina Z80) y
`Pillow` (imágenes). Tkinter 8.6 viene con Python en Windows. La pestaña
**Comunicaciones** usa `pyserial` para COM y `websockets` para WebSocket;
son dependencias opcionales y no afectan al núcleo.

```powershell
cd emu_cm7213
pip install z80 pillow pyserial websockets
python emu_gui.py
```

Opciones de la GUI (desde `emu_cm7213/`):

```powershell
python emu_gui.py --variant cyrillic --phosphor amber --scale 1
python emu_gui.py --screenshot captura.png
```

| Opción | Valores | Efecto |
|---|---|---|
| `--variant` | `latin`, `cyrillic` | Variante de fuente, teclado y temporización |
| `--phosphor` | `green`, `amber`, `white`, `blue`, `cyan` | Color del fósforo simulado |
| `--scale` | `1`, `2`, `3` | Zoom inicial de la imagen lógica |
| `--screenshot` | ruta | Abre la ventana, ejecuta una demo y guarda una captura |

El núcleo también se puede usar sin ventana (desde `emu_cm7213/`):

```powershell
python emu_cm7213.py --variant latin --png pantalla.png
```

---

## 3. La ventana

La ventana arranca a **1280×720**, con un mínimo de **1000×620** y zoom 1.
La sección izquierda es un `Canvas` negro que ocupa todo el espacio
disponible; la imagen del terminal se estira a ese rectángulo. La sección
derecha contiene un cuaderno con cuatro pestañas: **Entrada**, **Teclado**,
**Registros** y **Comunicaciones**.

### 3.1 Barra superior

| Control | Función |
|---|---|
| **Variante** | Cambia entre latina 60 Hz y cirílica 50 Hz; reinicia el terminal. |
| **Fósforo** | Cambia el color de la pantalla (verde, ámbar, blanco, azul, cian). |
| **Zoom** | 1, 2 o 3; afecta a las capturas de pantalla, no al tamaño de la ventana. |
| **Bloq Mayús** | Caps Lock del terminal (activo en bajo en el hardware). |
| **Líneas CRT** | Activa o desactiva las líneas de barrido en la imagen. |
| **Eco local (host)** | Activa el eco del host; arranca marcado. |
| **Reiniciar** | Vuelve a arrancar el BIOS con la variante y el eco actuales. |
| **Conjuntos** | Muestra los dos bancos de 128 glifos en la pantalla. |
| **Terminal** | Vuelve a la pantalla normal de un solo banco. |

La barra inferior muestra el estado de la CPU y del terminal: `PC`, `SP`,
cursor, índice de video, puerto `6Eh`, palabra de modo y control del 8255,
modos activos, `KB` (bytes en el buffer) y `RX` (bytes pendientes en la
UART).

### 3.2 Pestaña **Entrada**

* Campo de texto para enviar bytes a la UART como si vinieran del host.
* Botones con las secuencias ESC **efectivas** del BIOS: limpiar, home,
  gráficos, texto, identificar, página on/off, imprimir pantalla, imprimir
  línea, auto on/off, borrar línea/resto, índice inverso, reset suave,
  parpadeo on/off y campana.
* Controles de fila y columna para enviar `ESC Y` con el offset `20h`.
* El texto se envía byte a byte respetando XON/XOFF.

### 3.3 Pestaña **Teclado**

* Botones para ESC, TAB, BS, DEL, CR, LF, espacio, PAGE, PRINT, PF1-PF3 y
  las cuatro flechas.
* Casillas Shift y Ctrl.
* Instrucciones para usar el teclado físico del PC.
* Resumen de particularidades del firmware (Caps Lock, Shift+0, `¤`,
  buffer de 51 bytes y corrimiento del parser ESC).

La correspondencia entre el teclado del PC y la matriz del 8279 está en
`05_teclado.md`, §9. En el emulador Python el teclado del PC envía
**posiciones físicas**; la tabla del BIOS decide el carácter final. En el
emulador web, la variante latina mapea por el **carácter real** del teclado
(tabla `07B6h`, con Shift y AltGr) y la cirílica conserva la asignación
posicional de las fotos (tabla `077Ah`).

### 3.4 Pestaña **Registros**

| Campo | Contenido |
|---|---|
| **UART TX (terminal → host)** | Todo lo que el terminal transmite: teclas, XON/XOFF, identificación y ecos. |
| **UART RX (host → terminal)** | Todo lo que el host envía, incluido el eco local. |
| **Impresora (puerto 0x6D)** | Bytes aceptados por la impresora simulada. |

El botón **Limpiar registros** vacía los tres campos sin reiniciar el
terminal.

### 3.5 Pestaña **Comunicaciones**

Conecta la línea serie histórica con el exterior desde la misma ventana. El
selector ofrece **COM / WebSocket** y solo un transporte puede estar activo:

* **COM:** puerto de Windows, velocidad 300–9600 (9600 por defecto), 8N1 y
  XON/XOFF manual.
* **WebSocket:** cliente o servidor, con host/IP o URL, puerto, ruta, token
  opcional y TLS. El otro extremo puede ser otro emulador o un ComBridge.

La pestaña muestra estado, contadores TX/RX, registro y botones de
conectar/desconectar. Al conectar se desactiva el eco local y al desconectar
se restaura. La lógica está en `comunicaciones.py` y la GUI en `emu_gui.py`;
no hay una aplicación separada. El diseño completo está en
`11_puerto_com_adaptador.md`.

---

## 4. Modelo de emulación

### 4.1 CPU y memoria

El núcleo usa la clase `Z80Machine` del paquete `z80`. La ROM se carga en
`0000h-07FFh`; la RAM se inicializa a cero en `1000h-17FFh`. El BIOS se
ejecuta hasta el bucle principal `00D3h` y luego avanza por rodajas
(`pump`, `run_ticks`). No se emula el ciclo de reloj exacto ni el DMA del
8275; se modela el comportamiento observable.

### 4.2 Puertos

| Puerto | Chip | Modelo |
|---|---|---|
| `3Ch/3Dh` | 8275 | Comandos, parámetros, cursor y contadores |
| `5Ch/5Dh` | 8251 | Datos, estado, modo y comandos |
| `6Ch-6Fh` | 8255 | PA estado, PB impresora, PC handshake/strap, control |
| `74h/75h` | 8279 | FIFO de teclado y estado |
| `7Bh` | Salida local | Bytes enviados a `local_out` |

El 8255 se modela con la palabra `95h`: grupo A modo 0 (PA entrada,
PC4-PC7 salida) y grupo B modo 1 (PB salida, PC0-PC2 handshake, PC3
entrada). `_ppi_read_pc()` devuelve PC7-PC4 del latch, PC3 como strap,
PC2 = 0 (sin interrupción de impresora), PC1 = 1 (`/ACK` inactivo) y
PC0 = 1 (`/OBF` inactivo, impresora siempre lista). Los comandos BSR se
decodifican con el formato estándar (`D3-D1` = pin, `D0` = set/reset);
`05h` se registra como `INTE B`.

### 4.3 Video

El 8275 se decodifica a partir de los cuatro parámetros `4Fh, 57h,
79h/7Bh, 4Ah`. El emulador mantiene:

* 80 columnas × 24 filas;
* celda de 8×10 (latino, 60 Hz) o 8×12 (cirílico, 50 Hz);
* glifo de 8×8 con área activa 5×7;
* 90 caracteres por línea (modelo de 11,232 MHz de punto);
* 260 o 312 líneas totales;
* cursor de bloque del 8275;
* tabla de punteros de fila y bit de fila sucia.

La imagen lógica se genera a 640×240 o 640×288 y se **entrelaza**
duplicando cada línea de barrido: 640×480 a 60 Hz o 640×576 a 50 Hz. La
GUI estira esa imagen al `Canvas` negro. Las líneas CRT se pueden ocultar
para ver la imagen sin el efecto de barrido.

### 4.4 Generador de caracteres

`2716_G.BIN` se interpreta como dos bancos de 1 KB × 128 glifos × 8 bytes.
El banco 0 es latino/ASCII; el banco 1 es cirílico KOI-7 N2. El banco se
selecciona con `6Eh` bit 3. La demo **Conjuntos** muestra ambos bancos a
la vez usando `row_banks`; el hardware real solo muestra uno.

### 4.5 Teclado

El 8279 se modela como una FIFO de teclas. Cada tecla se representa por un
código de 6 bits más Shift (D6) y Ctrl (D7). El BIOS aplica la tabla
latina o cirílica, Caps Lock y la lógica de Shift/Ctrl. Las teclas
especiales (flechas, PF1-PF3, COPY, SCR, DEL) siguen el camino del
firmware, incluidas sus particularidades:

* PF1-PF3 envían `ESC P/Q/R`, pero el parser las ignora.
* Las flechas envían `ESC A/B/D/C`.
* COPY solicita Print Screen; SCR actúa sobre `SCROLL_PENDING`.
* La tecla `—` (código 55, asignación probable) siempre envía `5Fh`.

### 4.6 UART y eco del host

La UART es un 8251 sin FIFO. Cada byte recibido genera una interrupción y
se copia al buffer circular de 51 bytes. El control de flujo XON/XOFF se
modela con los mismos umbrales del BIOS (XOFF en 44, XON en 10).

El **eco local (host)** es una función del emulador, no del BIOS. Simula
una computadora que devuelve a la terminal lo que recibe:

* las flechas (`ESC A/B/C/D`) se devuelven para que el cursor se mueva;
* PF1-PF3 (`ESC P/Q/R`) y la identificación (`ESC / K`/`ESC / L`) **no** se
  devuelven, para no realimentar comandos;
* `CR` se convierte en `CR + LF`;
* `BS` se convierte en `BS + espacio + BS`;
* TAB, LF y los imprimibles se devuelven tal cual;
* los demás controles se ignoran.

El eco arranca **activado** para que al teclear se vea el texto en
pantalla. Se puede desactivar con la casilla **Eco local (host)**; en ese
caso el terminal se comporta como una terminal tonta real y el texto del
teclado solo sale por la UART.

Cuando se conecta un transporte externo (COM o WebSocket), el adaptador
desactiva el eco local para no duplicar los datos que devuelve el host real
y lo restaura al desconectar o si la conexión falla. El adaptador solo lee
`uart_tx` y escribe en `send_async()`; no toca la VRAM ni los registros del
8251. Un puerto COM y un WebSocket no pueden estar abiertos a la vez.

Cada byte recibido se registra en `uart_rx_log`, una lista persistente que
la GUI vacía en el campo **UART RX**. El registro es independiente de
`uart_rx`, que se consume al procesar la interrupción.

### 4.7 Arranque y reset

`boot()` ejecuta el BIOS hasta `00D3h`. Para que la ventana aparezca
limpia, simula 24 interrupciones de video y limpia las filas sucias en
ráfaga; el hardware real las limpia una por cuadro. `ESC b` se ejecuta
como en el firmware: reconstruye punteros, limpia variables, hace flush de
la UART, ejecuta `EI` y va a home; no borra la VRAM de inmediato, sino que
marca las filas sucias.

---

## 5. Verificación

`verificar_emulador.py` ejecuta el BIOS real y comprueba 49 condiciones.
No necesita ventana ni interacción.

```powershell
cd emu_cm7213
python verificar_emulador.py
```

Salida esperada:

```
Resultado: 49 OK, 0 fallos
```

### 5.1 Grupos de prueba

| Grupo | Qué comprueba |
|---|---|
| 1. Arranque | PC en `00D3h`, SP en `1080h`, pantalla vacía, cursor 0,0, PC3 latino |
| 2. 8255 BSR | `03h`→PC1, `0Dh`→PC6, `05h`→PC2/INTE B, `09h`→PC4, `08h`→reset PC4, `0Fh`→PC7 |
| 3. Variante cirílica | PC3=1, banco 1, celda 12 líneas, 50 Hz |
| 4. `ESC b` | Cursor a home, variables limpias, filas sucias, VRAM no borrada de inmediato |
| 5. Modo local | DLE desvía a `7Bh`, LF sale y se consume, segunda DLE no conmuta |
| 6. AUX_ESC | `ESC A` en auxiliar sale por UART, no por impresora; `ESC X` sale |
| 7. AUTO_PRINT | `ESC B` y LF disparan; SCR no dispara; SCR limpia `SCROLL_PENDING` |
| 8. Scroll | 30 líneas con una IRQ de video por cuadro; la última visible es `LINEA 29` |
| 9. Eco y RX | `q` sale y vuelve, CR→CR+LF, BS→BS+espacio+BS, flecha mueve cursor, PF1 no se ecoa |
| 10. Eco off | TX sale, RX vacío, no se dibuja |

### 5.2 Qué **no** prueba la suite

* No prueba el hardware real ni los tiempos exactos del 8275.
* No prueba la velocidad en baudios ni el formato físico de S2.
* No prueba la impresora real: el modelo siempre está lista.
* No prueba el teclado completo de la 7221/7300.
* No prueba la función física de PC4/PC6/PC7 ni los LEDs.
* No prueba el protocolo IRPR.

---

## 6. Capturas

| Archivo | Contenido |
|---|---|
| `fotos/captura_emulador.png` | Ventana completa de la GUI. |
| `fotos/captura_pantalla.png` | Solo la pantalla lógica, sin la interfaz. |
| `fotos/captura_conjuntos.png` | Demo de los dos bancos de caracteres. |
| `fotos/captura_intro.png` | Pantalla de introducción de la demo automática. |
| `fotos/captura_registros.png` | Pestaña Registros con TX, RX e impresora. |
| `fotos/pantalla_demo.png` | Pantalla generada por el núcleo headless. |

![Ventana del emulador con la demo de conjuntos](fotos/captura_emulador.png)

*Figura 1. Ventana completa de la GUI. La sección izquierda es el
`Canvas` negro con la pantalla entrelazada; la derecha muestra la pestaña
Entrada. La barra inferior resume el estado del BIOS y del 8255.*

![Pestaña Registros con TX, RX e impresora](fotos/captura_registros.png)

*Figura 2. Pestaña Registros. El campo UART TX muestra la tecla `q`; el
campo UART RX muestra el texto del host, la tecla y el comando `ESC V`;
el campo Impresora muestra la línea impresa.*

Las capturas de la GUI se generan desde `emu_cm7213/`:

```powershell
cd emu_cm7213
python emu_gui.py --screenshot ..\docs\fotos\captura_emulador.png
python capturar_registros.py
python capturar_conjuntos.py
```

La demo automática escribe una intro, muestra los dos conjuntos y guarda
`captura_intro.png`, `captura_pantalla.png` y la captura de ventana.
`capturar_registros.py` y `capturar_conjuntos.py` escriben en el directorio
actual; las copias archivadas están en `docs/fotos/`.

---

## 7. Limitaciones conocidas

1. **No es ciclo-exacto.** El Z80 ejecuta instrucciones, pero el emulador
   no modela los estados de espera, el DMA del 8275 ni los relojes reales.
2. **Temporización del 8275.** Se usa el modelo de 90 caracteres por línea
   (11,232 MHz de punto). El datasheet permite otra lectura de HRTC que
   daría 102 caracteres por línea; está documentada en `04`, §3.1.
3. **Puertos y straps.** La decodificación física exacta de ROM/RAM y la
   función de `7Bh` son hipótesis.
4. **Impresora.** El modelo siempre está lista y no simula tiempos de
   `ACK`/`BUSY`; `PRN_OUT` nunca se bloquea.
5. **Teclado.** Solo se modela la variante reducida de 64 códigos. El
   teclado completo de la 7221/7300 no está emulado.
6. **Color.** La pantalla se dibuja con un fósforo monocromo; no se emulan
   los 7 colores ni los atributos de la familia posterior.
7. **Serie.** No se modela la velocidad en baudios ni los errores de
   transmisión; el enlace es instantáneo.
8. **IRPR.** El BIOS no implementa un protocolo IRPR visible; el emulador
   solo modela la salida a impresora.

---

## 8. Resumen de certeza

| Elemento | Certeza |
|---|---|
| El emulador arranca el BIOS real y llega a `00D3h` | Confirmado |
| La pantalla reproduce 80×24 y ambos bancos | Confirmado |
| El teclado reproduce las tablas y modificadores | Confirmado |
| El eco del host es una función del emulador | Confirmado |
| El registro RX es independiente del consumo de la UART | Confirmado |
| La suite de 49 pruebas pasa | Confirmado |
| La temporización exacta del 8275 | Modelo muy probable; HRTC pendiente |
| La función física de PC4/PC6/PC7 y los LEDs | No confirmada |
| El teclado completo de la familia | Confirmado por fotos; no emulado |

---

## 9. Emulador web autocontenido

Además del emulador Python, el proyecto incluye
`../webemu_cm7213/CIDmulatorCID7205_5.html`:
un emulador fiel en **un solo archivo HTML**, sin instalación ni recursos
externos. Ejecuta el mismo BIOS y el mismo generador de caracteres sobre
`Z80.js` (MIT) y reproduce los periféricos, el teclado de las fotos y el
eco del host. `_5` añade comunicaciones opcionales por WebSocket o Web
Serial; sin transporte seleccionado se comporta como `_4`.

### 9.1 Contenido del archivo

| Elemento | Detalle |
|---|---|
| CSS | Hoja única incrustada, con la carcasa beige del CID 7300. |
| Núcleo Z80 | `Z80.js` de Molly Howell, MIT, inline. |
| ROM | `2716_95.BIN` y `2716_G.BIN` en base64, 2732 caracteres cada una. |
| Emulador | Memoria, 8255, 8275, 8279, 8251, impresora y salida local. |
| Interfaz | Teclado de 68 teclas, panel lateral, ayuda y depuración. |
| Comunicaciones | WebSocket cliente (JSON v1/base64) y Web Serial; un solo transporte, eco automático y contadores. |
| Pruebas | Fuera del HTML: `fuentes/pruebas.js` y `herramientas/probar_comunicaciones.js`, ejecutadas en Node. |

El archivo publicado mide **284.467 bytes** y su SHA-256 es
`34C54CABBFCD1AF6D79576828CBDB8FF6BC8112F693F8BD9437692233C4D0835`.
La versión `_4` (238.904 bytes, SHA-256
`B005B1D6EF62C4C9557AD5C76C8224BD0369B2242A9084ED3965388A882721C1`)
queda congelada. `_1` (232.922 bytes, SHA-256 `3413B1F1…D543`), `_2`
(238.805 bytes, SHA-256 `7E828511…7AD`) y `_3` (239.091 bytes, SHA-256
`80CB538A…A655`, con el texto de Ayuda ajustado por el usuario) quedan como
referencias anteriores.
No hay `fetch`, `XMLHttpRequest`, módulos ES, CDN, fuentes ni imágenes
externas. La única excepción son cuatro URL en comentarios de licencia del
núcleo Z80, que no se cargan. El `WebSocket` solo se crea cuando el usuario
pulsa **Conectar**; al cargar la página no se abre ninguna conexión de red.

### 9.2 Arranque y valores por defecto

* Variante **latina**, 60 Hz, lienzo de 640×480 y zoom 1.
* Eco local del host activado.
* Sonido activado: clic de teclado y timbre `BEL` sintetizados con Web
  Audio.
* Cursor visible y parpadeante a ~1 Hz.
* BIOS en `PC=00D3h`, `SP=1080h`, pantalla limpia.
* 68 teclas visibles: 64 de matriz y cuatro modificadores (Ctrl, Lock,
  Shift, Reset).
* La barra de estado empieza con `80 × 24 · 60 Hz · latino` y
  `P1 · 640 × 480`, antes de `CURSOR`.
* La placa `CM 7213` está en la esquina derecha de la base, sobre un fondo
  más claro que la carcasa; los LEDs `ALARM`/`ENLACE` quedan sobre las
  teclas ВШ/BS y ПЧ/COPY. Las teclas de control comparten un gris más
  oscuro, con las leyendas en negro, y el área oscura del teclado se ajusta
  a las teclas.
* La leyenda principal y la secundaria de cada tecla comparten tamaño y
  tipografía; las de función son algo menores. Los tamaños son fijos y
  están calculados para no salir de la tecla en todo el rango de escala.
  Las flechas de `⇥`, `⇤`, `↵` y del cursor conservan su tamaño grande.
* `ENLACE` se enciende mientras el eco local simula una computadora
  conectada y se apaga al desactivar el eco; `ALARM` sigue siendo una
  ayuda heurística.

La variante cirílica, la de las fotos, usa 50 Hz y 640×576. Cambiar de
variante reinicia el terminal porque el strap se lee al arrancar.

### 9.3 Verificación

Las 49 comprobaciones viven en `fuentes/pruebas.js` y se ejecutan aparte,
sin cargarse en el HTML:

```bat
node herramientas\probar_core.js
node herramientas\probar_pruebas.js
node herramientas\probar_teclado.js
node herramientas\probar_comunicaciones.js
```

Resultado de referencia:

```text
49 OK · 0 fallos
teclado latino OK
42 OK · 0 fallos   (comunicaciones)
```

`probar_teclado.js` recorre los 95 caracteres imprimibles del ASCII y
comprueba que cada uno sale por la UART con el código y el Shift correctos.
`probar_comunicaciones.js` prueba base64, URL WebSocket, el controlador con
un WebSocket falso y Web Serial con un puerto simulado (apertura 8N1,
escritura, cierre encadenado, contadores e invalidación de conexiones).
El HTML entregable no tiene pestaña de pruebas ni parámetro `?test=1`.

La versión `_2` corrige el teclado de la variante latina sin tocar el
núcleo: al pulsar una tecla del PC se ilumina la tecla virtual que lleva ese
carácter y se emite el carácter impreso; al pulsar una tecla virtual se
emite su carácter impreso. El código y el Shift siguen saliendo de la tabla
`07B6h`. La variante cirílica conserva la asignación posicional de las
fotos.

La versión `_3` completa la respuesta visual de los modificadores: Ctrl y
Shift se hunden y se tiñen de ámbar mientras están retenidos, tanto desde
el teclado físico como desde el virtual; Lock hace lo mismo mientras el
bloqueo está activo y da un pulso al conmutar. El punto rojo de la esquina
se retiró.

La versión `_4` reorganiza el panel lateral sin tocar el núcleo: la pestaña
Host queda entre Teclado y Depuración; los comandos rápidos y el control de
cursor pasan a Teclado, después de Teclas especiales; y los registros TX/RX,
impresora y salida local pasan al inicio de Depuración. La pestaña Registros
se retiró al quedar sin contenido. El texto de Ayuda recoge la revisión del
usuario.

También se comprobaron en Chromium: arranque en latino/60 Hz, teclado
virtual y físico, los 95 caracteres imprimibles, `1 2 3 4 q`, `Mayús+1`,
`Mayús+4`, `Mayús+A`, AltGr `@`, `:` y `*`, Enter, Retroceso, flechas,
estados pulsados de Ctrl, Shift y Lock, eco encendido y apagado, cambio a
cirílico y vuelta, parpadeo del cursor, clic y `BEL`, nueva disposición de
la base y de la barra de estado, vista de conjuntos, envío de texto y
hexadecimal, comandos rápidos, impresora, depuración y volcado de memoria.
En `_4` se comprobó además el orden de las pestañas, el contenido de cada
panel y que el host, los comandos rápidos, el cursor y los registros siguen
operativos desde su nueva ubicación.

La versión `_5` añade el panel de comunicaciones sin tocar `emu.js`:
**WebSocket** contra otro emulador, un ComBridge u host compatible, y **Web
Serial** para abrir un puerto USB-serie local desde Chrome/Edge. Sin
transporte, la página funciona como `_4`. El límite es 9600 baudios, 8N1 y
XON/XOFF manual; el eco se desactiva al conectar y se restaura al
desconectar. Se probó en Chromium la conexión WebSocket contra ComBridge con
`loop://`, el intercambio TX/RX y la restauración del eco. Web Serial se
probó con un puerto simulado y con la detección del navegador; falta la
validación con un adaptador físico. El detalle está en
`11_puerto_com_adaptador.md`.

El detalle de `_5` está en `../webemu_cm7213/README.md` y
`../webemu_cm7213/PLAN_TRABAJO.md`.

### 9.4 Limitaciones

Las limitaciones del núcleo son las mismas de la sección 7. El emulador web
añade las propias del navegador: la temporización depende de
`requestAnimationFrame`; no puede abrir un COM de Windows, solo Web Serial o
un nodo WebSocket; y Web Serial exige Chrome/Edge en `localhost` o HTTPS.
La validación con un adaptador USB-serie físico y un cable null-modem queda
pendiente. En latino el teclado del PC se mapea por carácter; en cirílico,
por posición física. El clic y el `BEL` son síntesis de la interfaz, no una
grabación; el cableado exacto de `PC7` al altavoz no está medido. La
asignación `—` = 55 es **probable** y `⇤` = 57 es **hipotética**; se
muestran como tales.
