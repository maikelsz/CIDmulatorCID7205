# Emulador web CID-7205 / SM-7213

**CID7205emu** es un emulador **fiel** de la videoterminal cubana CID-7205 (designación de exportación SM-7213) en un **único archivo autocontenido**.

Se emula la versión simplificada, más barata, de la videoterminal. Dispone de menos funciones, compatibilidad con otros estandares y conectividad que el modelo completo. 

| Capacidad completa | Este modelo | Comentario |
|---|---|---|
| 80×24 | Sí | 24 filas de 80 columnas, VRAM de 1920 bytes |
| 2 KB de buffer | Sí | RAM total de 2 KB, 1920 bytes de VRAM |
| 5×7 en celda 8×8 | Sí | Glifo de 8×8, área activa 5×7, celda 8×10/12 |
| Latinos + cirílicos | Sí | Dos bancos de 128 glifos; KOI-7 N2 en el banco 1 |
| 64 gráficos | Sí | Códigos pseudográficos, compartidos por ambos bancos |
| Parpadeo | Parcial | Cursor de bloque del 8275; el parpadeo de caracteres no se usa |
| Video inverso | Parcial | El cursor es a video inverso; no hay atributos por carácter |
| Colores | No en el BIOS | El 8275 puede atributos, pero el BIOS los enmascara |
| Dos regiones | No visible | No hay comandos de región en esta ROM; la página/scroll es lo más cercano |
| 11 directos + 46 especiales | No | El BIOS tiene 7 códigos de control + 26 letras ESC (con alias y errores) |
| VT-52 | Parcial | El repertorio y la identificación `ESC / K`/`ESC / L` son VT-52-like |
| VT-100 | No | No hay secuencias CSI/ANSI completas, ni modos de video, ni informes de estado |
| VT-240 | No | No hay rastro en el BIOS |
| Gráficos | Sí, pseudográficos | `ESC F` activa el mapa `5Fh-7Eh` → `00h-1Fh`; no es un modo de puntos |
| Impresora | Sí | Print screen, print line, auto print, aux on/off |
| IRPR | No visible | El 8255 es el candidato físico, pero el protocolo no está en el BIOS |
| S2 serie | Sí | 8251 a `5Ch/5Dh`, con XON/XOFF |
| IRPS | No visible | Podría ser hardware externo; no hay código |
| Teclado numérico | No en la variante fotografiada | 18 posiciones de expansión vacías y cubiertas; este BIOS no las soporta |

El BIOS es de 2 KB pero queda espacio de otros 2 KB que podían haber sido usados en la versión completa.

## 1. Cómo abrirlo

Doble clic en `CIDmulatorCID7205_5.html`, o arrástralo a cualquier navegador
moderno. También funciona servido por HTTP. `_1`–`_4` quedan congeladas como
referencia; `_5` añade el panel de comunicaciones **WebSocket / Web Serial**
sin cambiar el núcleo. Sin transporte seleccionado se comporta igual que `_4`.

No necesita instalación, conexión, CDN, archivos aparte ni permisos
especiales para el emulador base. Todo —HTML, CSS, JavaScript, núcleo Z80 y
las dos ROM en base64— está dentro del archivo. **Web Serial** sí exige
Chrome/Edge y servir la página por `http://localhost` o HTTPS; abrirla con
doble clic (`file://`) sigue funcionando para el terminal y para WebSocket,
pero el navegador no ofrece Web Serial en ese contexto.

## 2. Qué incluye

No es una simulación de comportamiento: ejecuta el BIOS original de 2 KB
sobre un núcleo Z80 y emula los periféricos que el firmware usa.

| Elemento | Detalle |
|---|---|
| CPU | Z80.js de Molly Howell (MIT); las 49 comprobaciones de regresión se ejecutan aparte, en Node. |
| BIOS | `2716_95.BIN` original, 2048 bytes, cargado en `0000h-07FFh`. |
| Caracteres | `2716_G.BIN` original, 2048 bytes, dos bancos de 128 glifos. |
| Pantalla | 80×24 caracteres; 640×576 (cirílico, 50 Hz) o 640×480 (latino, 60 Hz), con entrelazado por duplicación de líneas. |
| Periféricos | 8275, 8279, 8251 y 8255, además de impresora y salida local. |
| Teclado | 68 teclas visibles: 64 posiciones de matriz + Ctrl, Lock, Shift y Reset. |
| Carcasa | Beige derivada del CID 7300, LEDs `ВНИМАНИЕ ALARM` y `СВЯЗЬ ENLACE`, placa `CM 7213` en la esquina derecha. |
| Panel lateral | Controles del emulador, host virtual, comunicaciones, registros, depuración y ayuda. |

Las dos ROM se decodifican con `atob` y se comprueba su SHA-256 al arrancar:

```text
2716_95.BIN  CE1382DC094BF919577DD7E21803BE1B4DE0961BF392E35113F8A004832CF04E
2716_G.BIN   D7716F2F05BFDA31C5888F902521217655F7042AEEE679A7DB77C0E6B778E4B8
```

## 3. Arranque y valores por defecto

* Variante **latina**, 60 Hz y lienzo de 640×480.
* **Zoom 1**.
* **Eco local del host activado**: lo que se teclea sale por la UART y el
  host simulado lo devuelve, que es la única forma de que el BIOS dibuje.
* Fósforo verde, líneas de barrido activadas y cursor visible que parpadea
  a ~1 Hz.
* **Sonido activado**: clic sintetizado al pulsar teclas y timbre en `BEL`.
* BIOS en `PC=00D3h`, `SP=1080h`, pantalla limpia.

La variante se lee al arrancar; cambiarla reinicia el terminal. La variante
cirílica, la de las fotos, usa 50 Hz y 640×576.

## 4. Controles

### 4.1 Teclado del terminal

El teclado virtual reproduce la disposición de las fotos, no el orden de la
matriz. Las 68 teclas visibles son 15+15+15+15+8. Las cuatro teclas que no
pertenecen a la matriz son **Ctrl**, **Lock**, **Shift** y **Reset**.

* **Ctrl** y **Shift** del panel son interruptores fijos, como las casillas
  del emulador Python. Los del teclado físico del PC son momentáneos.
  Mientras están activos, la tecla virtual se hunde y se tiñe de ámbar.
* **Lock** conmuta el Caps Lock del terminal. La tecla se hunde y se tiñe de
  ámbar mientras el bloqueo está activo, y da un pulso al conmutar.
* **Reset** reinicia el hardware.
* En **latino** manda el carácter impreso en la tecla. Al pulsar una tecla
  del PC se ilumina la tecla virtual que lleva ese carácter y se envía el
  código y el Shift de la tabla `07B6h` que lo producen; al pulsar una tecla
  virtual se emite su carácter impreso. Por eso `1` escribe `1` y `Mayús+1`
  escribe `!`, aunque el código interno de esa posición sea otro; AltGr
  también se respeta. En **cirílico** se conserva la asignación posicional
  de las fotos, que es la que usa la tabla `077Ah`. La correspondencia
  completa está en `../docs/05_teclado.md`.
* `Esc` = AP 2/ESC (código 0), `Tab` = TAB (1), `Retroceso` = ВШ/BS (56),
  `Enter` = CR (58), `Supr` = ЗБ/DEL (59), `F1`–`F3` = PF1–PF3 (4–6),
  `Impr Pant` = ПЧ/COPY (8), `RePág`/`AvPág` = СБТ/SCR (3), flechas = 60–63.
* El teclado virtual muestra siempre los rótulos de las fotos (cirílico
  arriba, latino/símbolo abajo); la variante solo cambia la tabla del BIOS
  y el mapeo del teclado del PC.
* Las teclas de control usan un gris más oscuro y todas las leyendas son
  negras. La leyenda principal y la secundaria de cada tecla comparten
  tamaño y tipografía; las de función son algo menores. Los tamaños son
  fijos y están calculados para no salir de la tecla en todo el rango de
  escala; las flechas de `⇥`, `⇤`, `↵` y del cursor conservan su tamaño
  grande.

Dos asignaciones siguen siendo **probables o hipotéticas** y así se indican
en la ayuda y en los títulos de las teclas:

* `—` = código 55, asignación **probable** de `Ъ/_`.
* `⇤` = código 57, asignación **hipotética** de `LF`.

### 4.2 Panel lateral

| Pestaña | Contenido |
|---|---|
| **Pantalla** | Variante, fósforo, zoom 1/2/3, líneas de barrido, cursor y sonido. |
| **Teclado** | Ctrl/Shift/Lock, liberación de modificadores, teclas especiales, comandos rápidos, control de cursor (`ESC Y`) y notas de la variante. |
| **Host** | Envío de texto Latin-1, envío hexadecimal, eco local e impresora. |
| **Comunicaciones** | Selector WebSocket / Web Serial / Sin conexión, conexión, estado, contadores y registro de tráfico. |
| **Depuración** | UART TX, UART RX, impresora y salida local, con copia y limpieza; registros de la CPU, puertos, variables del BIOS, paso a paso, IRQ de video/teclado/UART y volcado de memoria. |
| **Ayuda** | Uso, atajos, historia, arquitectura, certeza, sonido, expansión y licencia. |

### 4.3 Atajos

* `Esc` en el terminal: tecla ESC del 7213.
* `Ctrl`/`Shift` físicos: modificadores momentáneos.
* `Bloq Mayús`: Caps Lock del terminal.
* `F1`–`F3`: PF1–PF3.
* `Impr Pant`: COPY.

Los controles del panel se desenfocan después de usarlos para que el teclado
siga enviando al terminal.

### 4.4 Comunicaciones externas

La pestaña **Comunicaciones** conecta la UART histórica con el exterior. Hay
tres modos excluyentes: **WebSocket**, **Web Serial** y **Sin conexión**. Solo
puede haber un transporte activo. Al conectar se desactiva el eco local y al
desconectar —o si la conexión falla— se restaura el valor que tenía; los
contadores TX/RX se reinician en cada conexión.

**WebSocket (nodo remoto).** La web actúa como cliente. El otro extremo puede
ser otro emulador en modo servidor, un ComBridge o un host compatible. Los
campos son host o URL completa, puerto (`8766` por defecto), ruta (`/com`),
token opcional y TLS. El protocolo es **JSON v1 con base64**: `hello`, `tx`,
`rx`, `ping` y `pong`. Un servidor admite un solo cliente.

**Web Serial (sin ComBridge).** La web abre directamente un adaptador
USB-serie del equipo. Requiere Chrome o Edge de escritorio y una página
servida por `http://localhost` o HTTPS; `file://` no ofrece esta API. Se elige
el puerto en el diálogo del navegador y se configura la velocidad
(**300–9600**, por defecto 9600), bits de datos, paridad y bits de parada
(**8N1** por defecto). El control de flujo es manual: el BIOS sigue enviando
XON/XOFF por la línea.

Para el uso local sin ComBridge basta servir la carpeta:

```bat
python -m http.server 8000
```

y abrir `http://localhost:8000/CIDmulatorCID7205_5.html`. Para conectar con un
COM real o con otro nodo:

```bat
:: GUI Python con COM local
python emu_gui.py --com COM3 --baud 9600 --connect

:: GUI Python como cliente WebSocket
python emu_gui.py --ws ws://192.168.1.50:8766/com --token clave --connect

:: GUI Python como servidor WebSocket
python emu_gui.py --ws-server 0.0.0.0:8766/com --token clave --connect

:: ComBridge: COM local, WebSocket y página servida
python puente_com.py --port COM3 --baud 9600 --serve --open
```

La GUI de Python integra COM y WebSocket (cliente o servidor) en la misma
ventana y la misma pestaña **Comunicaciones**. No existe un modo puerta
COM↔WebSocket dentro del emulador: para unir un COM con la red se usa
`puente_com.py`. El cable hacia el otro equipo es **null-modem/cruzado**
(TXD↔RXD, RXD↔TXD, GND↔GND) si el adaptador es DTE.

La integración WebSocket se probó contra ComBridge con `loop://`; Web Serial
se probó con un puerto simulado y con la detección del navegador. La
validación con un adaptador USB-serie físico y un cable null-modem queda
pendiente de disponer del hardware.

## 5. Host virtual y eco

El 7213 real **no tiene modo de escritura offline**: cada tecla se envía a
la UART y solo se dibuja cuando el host la devuelve. El emulador reproduce
esa cadena completa.

Con el eco activado, el host simulado:

* devuelve los caracteres imprimibles, TAB y LF;
* convierte CR en CR+LF;
* convierte BS en BS+espacio+BS;
* devuelve las flechas como `ESC A/B/C/D`;
* suprime `ESC P/Q/R`, `ESC / K`, `ESC / L` y las secuencias de
  identificación;
* ignora otros caracteres de control.

Con el eco desactivado se puede comprobar que el terminal transmite pero no
dibuja: es el comportamiento real sin host.

## 6. Pruebas

Las 49 comprobaciones del núcleo viven en `fuentes/pruebas.js`; las 42 de
comunicaciones, en `herramientas/probar_comunicaciones.js`. Todas se ejecutan
**fuera del HTML entregable**, desde Node:

```bat
node herramientas\probar_core.js
node herramientas\probar_pruebas.js
node herramientas\probar_teclado.js
node herramientas\probar_comunicaciones.js
```

El HTML publicado (`CIDmulatorCID7205_5.html`) no carga ni muestra la suite:
no hay pestaña de pruebas ni parámetro `?test=1`. Resultado de referencia:

```text
Arranque: PC=00D3h, SP=1080h, 62.130 instrucciones
49 OK, 0 fallos
teclado latino OK
42 OK, 0 fallos   (comunicaciones)
```

`probar_teclado.js` recorre los 95 caracteres imprimibles del ASCII y
comprueba que cada uno sale por la UART con el código y el Shift correctos.
`probar_comunicaciones.js` cubre base64, URL WebSocket, el controlador con un
WebSocket falso y Web Serial con un puerto simulado: apertura, 8N1, escritura,
cierre encadenado, contadores e invalidación de conexiones anteriores.

## 7. Construcción y auditoría

El HTML final se genera a partir de las fuentes:

```bat
python herramientas\construir.py
python herramientas\auditar.py CIDmulatorCID7205_5.html
```

`construir.py` inyecta CSS, Z80.js, las ROM en base64, el núcleo, el
controlador de comunicaciones y la interfaz en `fuentes/plantilla.html`, y
verifica el SHA-256 de las ROM. Las pruebas no se inyectan. `auditar.py`
comprueba que no haya recursos externos, que las ROM estén incrustadas y que
existan los elementos obligatorios —incluido el panel WebSocket/Web Serial—,
y rechaza los restos retirados (panel de pruebas, campos `PC`/`SP`/`INST.`,
cuello del monitor, pie de la base y rótulo de expansión). Acepta una ruta
opcional; sin argumento audita `CM7213.html`.

Estado de la versión publicada:

```text
CIDmulatorCID7205_5.html  284.467 bytes
SHA-256                   34C54CABBFCD1AF6D79576828CBDB8FF6BC8112F693F8BD9437692233C4D0835
```

`_4` (238.904 bytes, SHA-256
`B005B1D6EF62C4C9557AD5C76C8224BD0369B2242A9084ED3965388A882721C1`) queda
congelada como versión anterior, igual que `_1` (232.922 bytes, SHA-256
`3413B1F1…D543`), `_2` (238.805 bytes, SHA-256 `7E828511…7AD`) y `_3`
(239.091 bytes, SHA-256 `80CB538A…A655`). `construir.py` sigue generando
`CM7213.html` como nombre interno; el archivo versionado se copia y se audita
antes de publicarlo. El plan y las decisiones de comunicaciones están en
`../docs/11_puerto_com_adaptador.md`.

## 8. Modelo y limitaciones

Emulación fiel del BIOS, no ciclo-exacta:

* El 8275 se modela por comportamiento; el HRTC exacto no está confirmado.
* La impresora siempre está lista (el BIOS no tiene timeout).
* No se modelan los siete colores ni el teclado completo de la 7221/7300.
* La función física de `PC4`, `PC6`, `PC7` y de los LEDs no está confirmada.
* La IM 0 y el vector `RST 38h` son **muy probables**, no confirmados: el
  listado no contiene ninguna instrucción `IM`.
* El clic de teclado y el timbre `BEL` son síntesis de la interfaz, no una
  grabación. La foto confirma un altavoz, pero el cableado exacto de `PC7`
  al altavoz no está medido. No se modela la temporización de Baudios; la
  UART es funcional.
* El cursor parpadea en la interfaz a ~1 Hz; el 8275 lo genera por hardware,
  pero el BIOS no programa ese parpadeo.
* El teclado reducido tiene 64 posiciones de matriz; las 18 posiciones
  adicionales de las variantes completas están vacías y se muestran como
  una tapa ciega.

Las afirmaciones históricas y técnicas se clasifican como **confirmadas**,
**muy probables** o **hipótesis** en `../docs/README.md` y en los documentos
`../docs/01`–`../docs/10`.

## 9. Estructura de desarrollo

```text
webemu_cm7213/
  CIDmulatorCID7205_5.html  entregable publicado (WebSocket + Web Serial)
  CIDmulatorCID7205_4.html  versión anterior congelada (panel reorganizado)
  CIDmulatorCID7205_3.html  versión anterior (teclado y modificadores)
  CIDmulatorCID7205_2.html  versión anterior congelada
  CIDmulatorCID7205_1.html  versión anterior congelada
  CIDmulatorCID7205.html    copia heredada (no se publica)
  CM7213.html               salida interna de construir.py (no se publica)
  README.md            este documento
  ANALISIS_FACTIBILIDAD.md
  PLAN_TRABAJO.md
  fuentes/
    plantilla.html     esqueleto con marcadores
    estilo.css         carcasa, pantalla y panel
    z80.js             núcleo Z80 (MIT)
    emu.js             memoria, puertos y periféricos
    comunicaciones.js  controlador WebSocket / Web Serial
    pruebas.js         las 49 comprobaciones
    ui.js              interfaz, teclado y panel de comunicaciones
  herramientas/
    construir.py       genera CM7213.html
    auditar.py         auditoría de autocontención
    probar_core.js     arranque en Node
    probar_pruebas.js  suite en Node
    probar_teclado.js  mapa latino carácter -> tecla
    probar_comunicaciones.js  base64, WebSocket y Web Serial simulados
```

Solo `CIDmulatorCID7205_5.html` es necesario para usar el emulador. `fuentes/`
y `herramientas/` son material de desarrollo. El ComBridge y la GUI con COM
están en `../emu_cm7213/` (`puente_com.py`, `emu_gui.py`,
`comunicaciones.py`).

## 10. Licencia

El núcleo Z80 es `Z80.js` de Molly Howell, distribuido con licencia MIT.
El resto del emulador, la interfaz y la documentación se distribuyen con el
proyecto CID-7205 / SM-7213. Las ROM son los binarios originales y no se
modifican.
