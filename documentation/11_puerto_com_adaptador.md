# 11. Comunicaciones externas: COM, WebSocket y Web Serial

**Estado:** implementado y verificado en lo ejecutable; queda la validación
con hardware USB-serie físico.
**Fecha:** 29 de noviembre de 2026.
**Ámbito:** emulador Python (GUI integrada) y emulador web (`_5`).
**Restricción principal:** no modificar el núcleo, el BIOS, la ROM ni el
comportamiento histórico.
**Plataforma objetivo:** Windows 10/11.
**Velocidad máxima:** 9600 baudios.
**Versión web de partida:** `CIDmulatorCID7205_4.html` (congelada).
**Versión web publicada:** `CIDmulatorCID7205_5.html`.

---

## 1. Resumen ejecutivo

Se propone añadir a los emuladores de la CID-7205 / SM-7213 un **adaptador
de comunicaciones externas** que conecte la línea serie histórica de la
terminal con el exterior. El adaptador no forma parte del núcleo: no cambia
el BIOS, la ROM, el video, el teclado, el modelo del 8251 ni los comandos
documentados. Se limita a ocupar el lugar de la computadora host:

* lo que llega por el transporte externo se entrega a la terminal por su
  entrada serie histórica (`RX`, host → terminal);
* lo que la terminal transmite por su salida serie histórica (`TX`,
  terminal → host) se envía al transporte externo;
* la terminal muestra los datos recibidos con su propio BIOS y su propia
  pantalla, exactamente como si los hubiera enviado un host real.

La comunicación puede realizarse por **cuatro caminos**, seleccionables
desde la interfaz:

| Entorno | Transporte | Quién abre el puerto serie | Intermediario |
|---|---|---|---|
| Python | **COM** | `pyserial`, dentro del proceso del emulador | Ninguno |
| Python | **WebSocket** | Otro emulador, ComBridge u host compatible | Red Ethernet/TCP-IP |
| Web | **WebSocket** | Otro emulador, ComBridge u host compatible | Red Ethernet/TCP-IP |
| Web | **Web Serial** | El navegador, con la Web Serial API | Ninguno |

En Python, el transporte se elige en una **pestaña nueva de la GUI
existente** (`emu_gui.py`), no en una ventana compañera ni en un programa
aparte. La pestaña permite seleccionar **COM** o **WebSocket** e indica,
en el segundo caso, la **IP y el puerto del host**.

En la web, el panel de comunicaciones se añade a la versión `_5` y ofrece
**WebSocket** (contra otro emulador, un ComBridge u otro host compatible) y
**Web Serial** (acceso directo al puerto USB-serie desde el navegador, sin
ComBridge). El navegador **no puede abrir un COM directamente**: el modo
local de la web es Web Serial; el modo remoto es WebSocket. Sin ningún
transporte seleccionado, la web sigue funcionando exactamente como `_4`.

El extremo WebSocket no tiene por qué ser un ComBridge: puede ser otro
emulador que exponga su línea serie. Ese emulador puede, a su vez, usar COM
o conectar con otro nodo de la red. El WebSocket transporta el mismo flujo
TX/RX de la terminal, sin cambiar el núcleo.

El límite de velocidad es **9600 baudios** para todos los transportes. Los
valores por defecto se mantienen: **9600 8N1**, control de flujo
**XON/XOFF manual**, eco local **desactivado al conectar** y terminal sin
reiniciar al abrir o cerrar la comunicación.

El archivo web publicado es `CIDmulatorCID7205_5.html`; `_4` queda congelada
como versión anterior. Ninguna versión publicada se sobrescribe. La
integración se verificó con COM virtual `loop://`, WebSocket local contra
ComBridge y Web Serial simulado; la prueba con adaptador USB-serie físico y
cable null-modem queda pendiente.

---

## 2. Requisitos

### 2.1. Requisitos funcionales

| ID | Requisito | Estado |
|---|---|---|
| R1 | En Python se puede elegir **COM** o **WebSocket**. | Confirmado |
| R2 | En WebSocket se especifica la **IP o nombre del host** y el **puerto**. | Confirmado |
| R3 | La web dispone de **Web Serial** para usar sin ComBridge. | Confirmado |
| R4 | La web dispone de **WebSocket** para usar con otro emulador, ComBridge u host compatible. | Confirmado |
| R5 | La plataforma objetivo es **Windows 10/11**. | Confirmado |
| R6 | La velocidad máxima es **9600 baudios**. | Confirmado |
| R7 | En Python todo queda en el **mismo programa y la misma ventana**; la comunicación es una **pestaña adicional**. | Confirmado |
| R8 | No se modifica el núcleo, el BIOS, la ROM ni el comportamiento histórico. | Confirmado |
| R9 | La web sin transporte sigue funcionando sola, sin red y sin servidor. | Confirmado |
| R10 | `_4` no se modifica; la web con comunicaciones es `_5`. | Confirmado |
| R11 | El eco local se desactiva al conectar y se restaura al desconectar. | Confirmado |
| R12 | Se respeta el control XON/XOFF histórico y el buffer de la terminal. | Confirmado |
| R13 | Hay registros de tráfico, estado, contadores y errores. | Confirmado |
| R14 | El HTML sigue siendo autocontenido y sin recursos externos. | Confirmado |

### 2.2. Decisiones ya cerradas

* **Windows** como sistema principal.
* **9600 baudios** como máximo; no se planifican 19200 ni 115200.
* **GUI Python integrada**: se añade una pestaña a `emu_gui.py`; se
  descarta `emu_gui_com.py` y cualquier GUI separada.
* **Web Serial** como alternativa real sin ComBridge, no como nota al pie.
* **WebSocket como enlace entre nodos:** el extremo remoto puede ser otro
  emulador, un ComBridge o un host compatible; ese nodo puede usar COM o
  red en su propio lado.
* **Cliente y servidor:** la pestaña Comunicaciones permite que el emulador
  se conecte a otro nodo o exponga su propia línea para que otro nodo se
  conecte. Un solo cliente por nodo.
* **Sin modo puerta:** COM y WebSocket siguen siendo excluyentes. Para unir
  un COM con un WebSocket se usa ComBridge, no el emulador.
* **Cable null-modem:** el otro extremo es un PC con adaptador USB-serie y
  cable cruzado; si el adaptador resulta ser DCE, se documenta el cable
  directo como alternativa.
* **`_4` congelada**; la siguiente versión web es `_5`.

### 2.3. Decisiones cerradas

Todas las cuestiones de la sección 14 quedaron respondidas el 28 de
noviembre de 2026. No queda ninguna decisión de arquitectura pendiente;
solo la confirmación física del adaptador y del cable (P12).

---

## 3. Alcance y límites

### 3.1. Qué entra

* Abrir y cerrar un puerto **COM** local de Windows con `pyserial`:
  puerto, velocidad hasta 9600, bits, paridad, bits de parada y control de
  flujo.
* Conectar por **WebSocket** a otro emulador, ComBridge u host compatible
  que exponga la línea serie, indicando IP/nombre, puerto, ruta y, si se
  usa, token y TLS.
* Abrir un puerto serie local desde el navegador con **Web Serial**, sin
  ComBridge, en Chrome/Edge sobre Windows.
* Entregar los bytes recibidos a la cola del host y devolver a la línea los
  bytes que produce la UART de la terminal.
* Respetar el flujo XON/XOFF y los límites del buffer histórico.
* Registrar el tráfico en ambos sentidos, con marcas de tiempo.
* Reintentar la conexión sin reiniciar la terminal.
* Modo de prueba sin hardware: loopback, puerto virtual o transporte falso.
* Panel de comunicaciones en la web y pestaña **Comunicaciones** en la GUI.
* La web sigue siendo un solo archivo y funciona sin transporte.

### 3.2. Qué no entra

* No se modifica `emu_cm7213.py`, el BIOS, la ROM, las tablas de
  caracteres ni el modelo de temporización de la UART.
* No se modifica `emu.js`; el panel web se añade en la interfaz.
* No se abre un COM directamente desde el navegador: no es posible con las
  API disponibles. El modo local de la web es Web Serial.
* No se emula la temporización en baudios dentro del núcleo; el adaptador
  solo regula el ritmo de entrega.
* No se escribe en la VRAM ni se inyectan códigos de teclado para los datos
  externos.
* No se cambia el protocolo histórico, los umbrales XON/XOFF ni el
  significado de los comandos ESC.
* No se convierte la página web en una aplicación dependiente de un
  servidor: sin transporte debe seguir funcionando sola.
* No se sustituye la interfaz física S2 de una terminal real. El adaptador
  conecta la **PC** con su puerto serie; conectar una CID-7205 física es un
  proyecto aparte (niveles RS-232 o lazo de corriente, pinout y cable).
* No se crea una GUI compañera ni un proceso de interfaz separado.

### 3.3. Regla de oro

> El adaptador solo puede tocar la línea histórica de transmisión y
> recepción. Todo lo demás lo siguen haciendo el núcleo y el BIOS original.

En la práctica:

* datos externos → terminal: usar la cola de recepción del host
  (`send_async()` en Python, `rxQueue()`/`sendAsync()` en la web);
* terminal → externo: leer solo los bytes nuevos de `uart_tx` y escribirlos
  al transporte, sin alterar el estado interno;
* nunca llamar a `key_async()` para datos que vienen del exterior;
* nunca escribir en `vram`, `memory` ni en los registros del 8251 desde el
  adaptador.

---

## 4. Línea base actual

| Elemento | Estado | Observación |
|---|---|---|
| Núcleo Python | `emu_cm7213/emu_cm7213.py` | Z80, memoria, 8251, 8275, 8279, 8255, teclado y video. **No se tocó.** |
| GUI Python | `emu_cm7213/emu_gui.py` | Cola de host, eco local, registros TX/RX, XON/XOFF y pestaña **Comunicaciones** con latido de 8 ms. |
| Suite Python | `emu_cm7213/verificar_emulador.py` | **49 OK, 0 fallos**. |
| Transporte Python | `emu_cm7213/comunicaciones.py`, `probar_comunicaciones.py` | COM/WebSocket cliente y servidor; **34 OK, 0 fallos**. |
| ComBridge | `emu_cm7213/puente_com.py`, `probar_puente.py` | COM↔WebSocket y HTML; **6 OK, 0 fallos**. |
| Núcleo web | `webemu_cm7213/fuentes/emu.js` | `uartRx`, `uartRxLog`, `uartTx`, `rxQueue`, `send`, `sendAsync`. **No se tocó.** |
| UI web | `webemu_cm7213/fuentes/ui.js` | Envío de host, registros, estado, teclado y panel de comunicaciones. |
| Web actual | `webemu_cm7213/CIDmulatorCID7205_5.html` | **284.467 bytes**, SHA-256 `34C54CABBFCD1AF6D79576828CBDB8FF6BC8112F693F8BD9437692233C4D0835`. Panel WebSocket/Web Serial. |
| Web anterior | `webemu_cm7213/CIDmulatorCID7205_4.html` | **238.904 bytes**, SHA-256 `B005B1D6EF62C4C9557AD5C76C8224BD0369B2242A9084ED3965388A882721C1`. Congelada: teclado latino, modificadores y panel reorganizado. |
| Web anterior | `webemu_cm7213/CIDmulatorCID7205_3.html` | **239.091 bytes**, SHA-256 `80CB538A75C6101B85448EA4D8907B6E691B355DAB3C56EB53BF823FA318A655`. Texto de Ayuda ajustado por el usuario. |
| Web anterior | `webemu_cm7213/CIDmulatorCID7205_2.html` | **238.805 bytes**, SHA-256 `7E828511940A07D451B10F90760F8456C272CB88B773228738BD03332B8247AD`. Congelada como referencia. |
| Web anterior | `webemu_cm7213/CIDmulatorCID7205_1.html` | **232.922 bytes**, SHA-256 `3413B1F1DA7B0E3BF299E5F6AEE1677382B516019989C3A4405DCAB12EE5D543`. Congelada como referencia. |
| Copia heredada | `webemu_cm7213/CIDmulatorCID7205.html` | Copia de trabajo heredada; puede contener una versión anterior. No debe publicarse como versión nueva. |
| `CM7213.html` | Artefacto interno | Salida de `construir.py`; se copia al nombre versionado y se audita antes de publicar. No se distribuye. |

La versión `_1` contiene los rótulos corregidos (`ВШ/BS`, `, <`, `/ ?`,
`. >`) y los tamaños fijos de letra. `_2` añade el remapeo por carácter del
teclado latino. `_3` completa el aspecto de los modificadores. `_4`
reorganiza el panel lateral: Host entre Teclado y Depuración, comandos
rápidos y cursor en Teclado, y registros al inicio de Depuración. `_5`
añade Comunicaciones entre Host y Depuración sin alterar el núcleo ni el
resto de paneles.

---

## 5. Puntos de conexión existentes

### 5.1. Núcleo Python

| Elemento | Uso previsto en el adaptador |
|---|---|
| `uart_rx` | Cola viva host → terminal. El adaptador añade bytes con `send_async()`. |
| `uart_rx_log` | Historial de recepción. Solo lectura para diagnósticos. |
| `uart_tx` | Lista terminal → host. El adaptador guarda un índice y lee solo los bytes nuevos. |
| `send_async(data)` | Encola bytes del host sin bloquear. Es la vía de entrada. |
| `pump(ticks)` | Ejecuta la CPU y atiende interrupciones. El adaptador lo llama periódicamente. |
| `service_uart()` | Servicio bloqueante. No se usa en el bucle de tiempo real. |
| `host_echo` | Eco local del host. Se desactiva al conectar un transporte real. |
| `key_async(code)` | Teclado físico. No se usa para datos externos. |

La GUI ya implementa el comportamiento que hay que conservar:

* `_feed_host()` envía como máximo 4 bytes por tick y solo si
  `len(vm.uart_rx) < 8`;
* si la terminal envía XOFF (`13h`), deja de alimentar el host;
* si envía XON (`11h`), reanuda;
* si el XON se pierde, tiene una red de seguridad de 0,6 s y comprueba
  `memory[1033h] < 12` (contador del buffer de teclado);
* `_drain_logs()` detecta XOFF/XON en el flujo `uart_tx`.

El adaptador debe reproducir esa lógica, no cambiarla.

### 5.2. Núcleo web

| Elemento | Uso previsto |
|---|---|
| `uartRx` | Cola viva host → terminal. |
| `uartRxLog` | Historial de recepción. |
| `uartTx` | Flujo terminal → host. |
| `rxQueue(data)` | Encola bytes del host. |
| `send(data)` | Encola y sirve la UART (bloqueante). |
| `sendAsync(data)` | Encola sin bloquear. |
| `hostEcho` | Eco local; se desactiva al conectar un transporte real. |

La UI actual usa `sendHostBytes()` para el host virtual. El panel de
comunicaciones debe usar la misma vía y leer los deltas de `vm.uartTx` que
ya se usan para los registros. El núcleo `emu.js` no se modifica.

### 5.3. Consecuencia arquitectónica

El adaptador se conecta **en el borde del host**, no en el interior del
BIOS. Esto es lo que permite afirmar que no se toca la funcionalidad
histórica: los bytes siguen entrando por la misma cola y saliendo por la
misma UART; el BIOS sigue haciendo el eco, el control de flujo, el cursor y
el video como siempre.

### 5.4. Hallazgo sobre el ritmo de la GUI

La GUI actual alimenta el host con **4 bytes cada 16 ms** (≈250 B/s). Eso
basta para el uso manual, pero no para 9600 baudios, que en 8N1 son
**960 B/s**. El adaptador necesita un latido más fino:

* tick de comunicaciones de **8 ms** (125 Hz);
* **20.000 ciclos** por tick, para conservar la velocidad de 2,5 MHz
  (20.000 × 125 = 2,5 M);
* hasta **8 bytes** por tick y solo si `len(vm.uart_rx) < 8`;
* el dibujo puede seguir actualizándose cada 16 ms (60 Hz), aunque el
  latido de comunicación sea de 8 ms.

Esto es un cambio en el bucle de la GUI, no en el núcleo. Se validará con
la prueba de throughput de la sección 10.4.

---

## 6. Arquitectura propuesta

### 6.1. Python: una sola aplicación, una pestaña nueva

```text
┌──────────────────────────────────────────────────────────────────┐
│ emu_gui.py  (mismo proceso, misma ventana)                        │
│                                                                  │
│  ┌──────────────────────┐   ┌─────────────────────────────────┐  │
│  │ Pantalla, teclado,   │   │ Pestaña Comunicaciones          │  │
│  │ Entrada, Registros   │   │  Transporte: (•) COM  ( ) WS    │  │
│  └──────────────────────┘   │  COM: puerto, 9600 8N1...       │  │
│                             │  WS: host/IP, puerto, token...  │  │
│                             └───────────────┬─────────────────┘  │
│                                             │                    │
│                             ┌───────────────▼─────────────────┐  │
│                             │ Capa de transporte              │  │
│                             │  COM  → pyserial                │  │
│                             │  WS   → cliente WebSocket       │  │
│                             └───────┬─────────────────┬───────┘  │
│                                     │                 │          │
│                          host→term  │                 │ term→host│
│                          send_async │                 │ uart_tx  │
│                             ┌───────▼─────────────────▼───────┐  │
│                             │ CM7213 (núcleo, sin cambios)    │  │
│                             │ 8251 → BIOS → VRAM → pantalla   │  │
│                             └─────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────┘
          │ COM local                              │ WebSocket
          ▼                                        ▼
   Puerto COM de Windows                  Otro emulador / ComBridge
   (p. ej. COM3)                          (IP:puerto indicados)
```

El adaptador corre en el mismo proceso que el núcleo Python. No se crea
una segunda ventana ni un segundo programa. La pestaña **Comunicaciones**
se añade al cuaderno existente, después de **Registros**. La GUI conserva
pantalla, teclado, variante, fósforo, capturas, registros y pruebas.

### 6.2. Web: panel con WebSocket o Web Serial

```text
┌────────────────────────── CIDmulatorCID7205_5.html ──────────────────────────┐
│ Panel Comunicaciones                                                         │
│   (•) WebSocket (nodo remoto)   ( ) Web Serial (sin ComBridge)   ( ) Sin conexión│
│          │                              │                                    │
│          │ ws://host:puerto             │ navigator.serial                    │
│          ▼                              ▼                                    │
│   Otro emulador / ComBridge       Navegador → driver USB-serie               │
│   (expone la línea serie)         (Chrome/Edge, contexto seguro)             │
│          │                              │                                    │
│          └──────────────┬───────────────┘                                    │
│                         ▼                                                    │
│                 rxQueue / uartTx                                             │
│                         ▼                                                    │
│                 CM7213 web (emu.js sin cambios) → canvas                     │
└──────────────────────────────────────────────────────────────────────────────┘
```

La página sigue siendo un solo archivo. El panel se incrusta en el HTML y
solo se activa cuando el usuario pulsa **Conectar**. Sin transporte, la
página funciona exactamente igual que `_4`.

### 6.3. Responsabilidades

| Componente | Responsabilidad |
|---|---|
| `emu_gui.py` | Mostrar la pestaña Comunicaciones, conectar la cola del host con el transporte y conservar la GUI actual. |
| Capa de transporte Python | Abrir COM o WebSocket, leer/escribir bytes, aplicar XON/XOFF, registrar y reconectar. |
| Núcleo Python/web | Ejecutar el BIOS, la UART, el video y el teclado. Sin cambios. |
| `ComBridge` / `puente_com.py` | Abrir el COM del host, servir WebSocket, registrar y aplicar el flujo. |
| Otro emulador / host | Exponer o consumir la línea serie por WebSocket; puede usar COM o red en su propio lado. |
| Panel web | Elegir WebSocket o Web Serial, enviar/recibir bytes, mostrar estado y registros. |
| Navegador (Web Serial) | Pedir permiso, abrir el puerto USB-serie y entregar los flujos de lectura/escritura. |
| Usuario | Elegir transporte y parámetros; conectar el cable adecuado. |

### 6.4. Matriz de transportes

| Transporte | Dónde | Abre el puerto | Extremo remoto | ¿Contexto seguro? | Navegador |
|---|---|---|---|---|---|
| **COM** | Python | `pyserial` | — | No aplica | Windows |
| **WebSocket** | Python | El nodo remoto | Otro emulador, ComBridge u host | No aplica | Windows |
| **WebSocket** | Web | El nodo remoto | Otro emulador, ComBridge u host | No para `ws://` desde una página HTTP; sí para `wss://` desde HTTPS | Chromium, Firefox |
| **Web Serial** | Web | El navegador | — | **Sí**: `https://` o `http://localhost` | Chrome/Edge |

Nota importante: en la web no hay un modo «COM directo». El navegador no
puede abrir un puerto COM por sí mismo. El modo local se llama **Web
Serial**; el modo remoto se llama **WebSocket**.

### 6.5. Selección y exclusividad

* Solo hay **un transporte activo** a la vez.
* Al cambiar de transporte hay que desconectar el actual.
* La conexión no es automática al abrir la página ni la GUI.
* Si el transporte falla, el emulador sigue funcionando; solo se pierde la
  comunicación externa.
* La web sin transporte no hace ninguna petición de red.

### 6.6. Topologías de red

El WebSocket no está atado a un ComBridge. El extremo remoto es un **nodo**
que expone la línea serie. Tres topologías válidas:

1. **Emulador ↔ emulador.** El emulador A se conecta como cliente al
   emulador B, que expone su línea serie como servidor WebSocket. B puede,
   a su vez, usar COM o conectar con otro nodo.
2. **Emulador ↔ ComBridge ↔ COM.** El ComBridge abre un puerto COM real y
   lo publica por WebSocket; el emulador se conecta como cliente.
3. **Emulador ↔ host compatible.** Otro programa que hable el protocolo
   JSON v1 expone la línea serie.

La cadena puede continuar: cada nodo decide si usa COM o WebSocket en su
propio lado. El límite es que cada enlace transporta el mismo flujo TX/RX
y que el adaptador no toca el núcleo. Un nodo elige cliente o servidor, no
ambos a la vez, y no actúa como puerta COM↔WebSocket; para eso está
ComBridge.

---

## 7. Diseño de la parte Python

### 7.1. Archivos

| Archivo | Función |
|---|---|
| `emu_cm7213/emu_gui.py` | **Se modificó**: pestaña Comunicaciones, controles, latido de 8 ms, alimentación y drenaje del transporte. |
| `emu_cm7213/comunicaciones.py` | Biblioteca de transporte: COM con `pyserial`, WebSocket cliente/servidor con `websockets`, protocolo, estados y registros. No contiene GUI. |
| `emu_cm7213/puente_com.py` | ComBridge COM↔WebSocket, servidor HTML opcional, token y TLS. |
| `emu_cm7213/probar_comunicaciones.py` | Pruebas unitarias con transporte falso y servidor WebSocket local. |
| `emu_cm7213/probar_puente.py` | Pruebas del ComBridge y del HTML servido. |
| `emu_cm7213/README.md` | Guía de la GUI, instalación y uso. |

No se crea `emu_gui_com.py` ni ninguna ventana compañera. La aplicación
sigue siendo `emu_gui.py`; la capa de transporte se separó para poder
probarla sin Tkinter.

No se modifican `emu_cm7213.py`, el BIOS ni la ROM.

### 7.2. Pestaña **Comunicaciones**

La pestaña se añade después de **Registros** y contiene:

#### Transporte

* Botones de opción: **COM (pyserial)** y **WebSocket (nodo remoto)**.
* Al cambiar de opción se muestran solo los campos del transporte elegido.
* Si hay una conexión activa, el cambio pide desconectar primero.

#### Grupo COM

| Control | Valores | Valor por defecto |
|---|---|---|
| Puerto | Lista de puertos detectados (`COM1`, `COM3`, …) y botón **Actualizar** | El primero disponible |
| Velocidad | 300, 600, 1200, 2400, 4800, **9600** | **9600** |
| Bits de datos | 8 (fijo; el BIOS usa 8N1/7E1/7O1) | 8 |
| Paridad | Ninguna, par, impar | Ninguna |
| Bits de parada | 1, 2 | 1 |
| Flujo | XON/XOFF manual (fijo) | XON/XOFF |
| DTR / RTS | Casillas opcionales para adaptadores USB-serie que lo exijan | Desactivadas |
| Botones | **Conectar** / **Desconectar** | — |

No se ofrece 19200 ni 115200. La lista se detiene en 9600.

#### Grupo WebSocket

| Control | Valores | Valor por defecto |
|---|---|---|
| Host / IP | Nombre o dirección del nodo (otro emulador o ComBridge) | `127.0.0.1` |
| Puerto | Puerto TCP del WebSocket | `8766` |
| Ruta | Ruta del endpoint | `/com` |
| Token | Token de sesión, si el puente lo exige | Vacío |
| TLS | Casilla para usar `wss://` | Desactivada |
| Botones | **Conectar** / **Desconectar** | — |

El modo WebSocket **no pide un puerto COM local**: la línea la abre el nodo
remoto (otro emulador o ComBridge). La implementación no solicita al nodo la
lista de puertos ni envía una orden `open`: el usuario configura el host,
puerto y ruta, y el nodo remoto elige su propia línea en su GUI o CLI.

#### Grupo común

* Estado: `DESCONECTADO`, `ABRIENDO`, `CONECTADO`, `PAUSADO_POR_TERMINAL`,
  `ERROR_PUERTO`, `ERROR_RED`, `CERRANDO`.
* Contadores: bytes TX, bytes RX, tramas, errores, reconexiones.
* Último error, con texto claro.
* Registro de comunicaciones con marcas de tiempo y botón **Limpiar**.
* Casilla **Eco local (host)**: se desactiva al conectar y se restaura al
  desconectar; muestra un aviso de doble eco.
* Botón **Probar loopback** (opcional): envía una secuencia y comprueba la
  devolución con un puerto virtual o un transporte falso.

### 7.3. Integración con el bucle de la GUI

La GUI actual tiene un solo `_tick()` de 16 ms que llama a `_feed_host()`,
`vm.pump(40000)` y `_drain_logs()`. Para 9600 hace falta:

1. **Latido de comunicaciones de 8 ms** con `vm.pump(20000)`, para mantener
   2,5 MHz y duplicar la frecuencia de alimentación.
2. **Dibujo y actualización de pantalla cada 16 ms** (o cada dos latidos),
   para no duplicar el trabajo de video.
3. `_feed_host()` ampliado para tomar bytes del transporte activo y del
   campo manual **Entrada**, con prioridad justa y el mismo límite
   `len(vm.uart_rx) < 8`.
4. `_drain_logs()` ampliado: después de volcar los registros, envía los
   bytes nuevos de `uart_tx` al transporte.
5. El XON/XOFF se detecta igual que ahora: `13h` pausa, `11h` reanuda,
   red de seguridad de 0,6 s y `KB_COUNT < 12`.
6. Al conectar: `host_echo` se desactiva; al desconectar se restaura el
   valor que tenía el usuario.
7. Al cerrar la ventana: se cierran transporte e hilos, sin reiniciar la
   terminal ni borrar la pantalla.

La cola manual de **Entrada** sigue funcionando con el transporte
desconectado. Con transporte conectado, el adaptador es la fuente
principal; el campo manual puede seguir disponible para pruebas, pero no
debe competir por el flujo. La prioridad exacta se decide en la
implementación.

### 7.4. Hilos y concurrencia

* El puerto COM y el WebSocket se leen en un **hilo lector** que deposita
  los bytes en una cola acotada.
* La escritura se hace en un **hilo escritor** o en una cola de salida,
  para no bloquear el bucle de Tkinter.
* La interfaz solo se actualiza desde el hilo principal, con `after()`.
* El cierre ordenado detiene los hilos, vacía las colas y cierra el puerto
  o el socket.
* Un error de red o de puerto no debe bloquear la GUI ni reiniciar el
  núcleo.

### 7.5. WebSocket de Python: cliente y servidor

El modo WebSocket conecta la línea serie de la terminal con otro **nodo**:
otro emulador, un ComBridge o un host compatible. El nodo remoto puede, a
su vez, usar COM o red en su propio lado.

* URL de cliente: `ws://host:puerto/ruta` o `wss://host:puerto/ruta`.
* Valor por defecto: `ws://127.0.0.1:8766/com`.
* Handshake: `hello` con token y cliente; respuesta `hello` con estado.
* El nodo remoto abre su propia línea; el cliente solo intercambia `tx`/`rx`.
  No se envía una orden `open` con puerto y velocidad.
* **Papel implementado:** el emulador puede ser cliente o servidor, con
  selector. El servidor expone su línea serie en una IP y un puerto y acepta
  un cliente (P1/P1b).
* El cliente Python reintenta con espera creciente (1 s, 2 s, 5 s) sin
  reiniciar la terminal. La web no reconecta sola: el usuario pulsa
  **Conectar** de nuevo.
* Ping/pong para detectar conexiones muertas.
* Los bytes viajan en base64; el contenido es transparente.
* Tamaño máximo de trama: 64 KiB.

### 7.6. Estados y errores

Estados mínimos:

* `DESCONECTADO`
* `ABRIENDO`
* `CONECTADO`
* `PAUSADO_POR_TERMINAL` (XOFF)
* `ERROR_PUERTO`
* `ERROR_RED`
* `CERRANDO`

Errores típicos: puerto inexistente, puerto ocupado, permisos, cable
desconectado, driver ausente, timeout de escritura, host inaccesible,
token incorrecto, TLS inválido. Ninguno debe reiniciar la terminal ni
borrar la pantalla.

### 7.7. Línea de comandos (opcional)

La pestaña es la vía principal. Como comodidad se pueden aceptar opciones
que preseleccionen el transporte y conecten al arrancar:

```bat
python emu_gui.py --com COM3 --baud 9600
python emu_gui.py --ws ws://192.168.1.50:8766/com --token ...
```

No se crea un modo headless separado. Las pruebas unitarias usan
`comunicaciones.py` con un transporte falso, sin Tkinter. Si se necesita
un modo sin ventana para automatización, se decide en la sección 14.

---

## 8. Diseño de la parte web

### 8.1. Panel de comunicaciones

La pestaña o panel **Comunicaciones** se añade a la UI de `_5`, sin tocar
`emu.js`. Contiene:

* Selector de transporte: **WebSocket (nodo remoto)**, **Web Serial (sin
  ComBridge)** o **Sin conexión**.
* Grupo WebSocket: host/IP, puerto, ruta, token, TLS y botones Conectar /
  Desconectar.
* Grupo Web Serial: botón **Elegir puerto**, velocidad hasta 9600, 8N1,
  paridad, bits de parada y botones Conectar / Desconectar.
* Estado, contadores TX/RX, último error y registro con marcas de tiempo.
* Casilla de eco local, con aviso de doble eco; se desactiva al conectar.
* Botón **Limpiar registro**.
* Aviso de que solo hay un transporte activo y de que la página sigue
  funcionando sin conexión.

### 8.2. WebSocket en la web

* El panel se conecta a `ws://host:puerto/ruta` o `wss://...`.
* Valor por defecto: `ws://127.0.0.1:8766/com`.
* El nodo remoto abre la línea serie; puede ser otro emulador, un ComBridge
  o un host compatible. La página no necesita `pyserial`.
* El protocolo es el mismo de la sección 8.4.
* Si la página se sirve por HTTPS, un `ws://` es contenido mixto y el
  navegador lo bloquea: hay que usar `wss://` o servir la página por HTTP.
* Si la página se abre con `file://`, el WebSocket puede fallar o tratar el
  origen como `null`. Para un uso fiable, el nodo que sirve la página debe
  ofrecer un modo `--serve` (ComBridge) o el usuario debe servirla por HTTP
  local.
* Para un nodo remoto, este debe escuchar explícitamente en una interfaz de
  red (`--host 0.0.0.0` o la IP concreta), con token y, preferiblemente,
  TLS. No se expone por defecto.
* El panel no se conecta solo al cargar la página.

### 8.3. Web Serial: explicación detallada

#### Qué es

**Web Serial** es una API del navegador que permite a una página web abrir
un puerto serie del equipo local y leer/escribir bytes, sin ningún programa
intermedio. No es un COM virtual, no es un WebSocket y no necesita
ComBridge. El navegador habla con el driver del adaptador USB-serie
(CH340, CP210x, FTDI, PL2303, etc.) y entrega a la página un flujo de
lectura y otro de escritura.

En la práctica, para el emulador:

* el usuario pulsa **Elegir puerto**;
* el navegador muestra su diálogo de puertos serie;
* el usuario selecciona el adaptador y concede permiso;
* la página abre el puerto a 9600 8N1;
* los bytes recibidos se entregan a `vm.rxQueue()`/`sendAsync()`;
* los bytes de `vm.uartTx` se escriben en el puerto.

#### Requisitos

| Requisito | Detalle |
|---|---|
| Navegador | **Chrome o Edge de escritorio** basados en Chromium (versión 89 o superior). |
| Sistema | **Windows 10/11** con el driver del adaptador instalado. |
| Contexto seguro | La página debe servirse por **HTTPS** o desde **`http://localhost`** / `http://127.0.0.1`. |
| `file://` | **No funciona** desde un archivo abierto con doble clic. |
| Permiso | El usuario debe elegir el puerto y conceder permiso; no hay acceso silencioso. |
| Puerto libre | Otro programa (PuTTY, Arduino IDE, etc.) no debe tener el puerto abierto. |
| Gesto de usuario | La apertura debe originarse en una acción del usuario (clic en Conectar). |

#### Cómo usarlo sin ComBridge

1. Guarde `CIDmulatorCID7205_5.html` en una carpeta.
2. Abra una consola en esa carpeta y sirva el archivo por HTTP local:

   ```bat
   python -m http.server 8000 --bind 127.0.0.1
   ```

3. Abra `http://localhost:8000/CIDmulatorCID7205_5.html` en Chrome o Edge.
4. En **Comunicaciones**, elija **Web Serial**.
5. Pulse **Elegir puerto** y seleccione el adaptador USB-serie.
6. Compruebe 9600 8N1 y pulse **Conectar**.
7. Abra el otro extremo (o use un cable loopback) y pruebe el envío.

Este servidor HTTP es **estático**: solo entrega el HTML. No abre el
puerto serie, no hace de puente y no necesita `pyserial`. Es la forma
sencilla de dar a la página el contexto seguro que exige Web Serial.

También se puede publicar el HTML en un sitio HTTPS, pero para uso local
basta `http://localhost`. Si el archivo se abre con doble clic (`file://`),
la web sigue funcionando como `_4`, pero **Web Serial no está disponible**.

#### Flujo de la API (ilustrativo)

```js
const port = await navigator.serial.requestPort();
await port.open({
  baudRate: 9600,
  dataBits: 8,
  stopBits: 1,
  parity: "none",
  flowControl: "none"
});

const reader = port.readable.getReader();
const writer = port.writable.getWriter();

// Leer: reader.read() → Uint8Array → vm.rxQueue(...)
// Escribir: writer.write(Uint8Array) → uartTx
```

El código real está en `webemu_cm7213/fuentes/comunicaciones.js` y se integra
en la UI de `_5`; aquí solo se documenta el flujo.

#### Limitaciones que hay que explicar al usuario

* **No funciona en Firefox ni Safari.** Solo Chrome/Edge de escritorio.
* **No funciona desde `file://`.** Hay que servir la página por
  `localhost` o HTTPS.
* **No hay lista silenciosa de puertos.** `navigator.serial.getPorts()`
  solo devuelve los puertos ya autorizados; para elegir uno nuevo hace
  falta `requestPort()` y un clic del usuario.
* **El puerto es exclusivo.** Si otro programa lo tiene abierto, la
  apertura falla. Hay que cerrar PuTTY, el IDE de Arduino, etc.
* **El permiso es por origen.** Cambiar de `localhost:8000` a otro puerto
  o a otro dominio puede exigir volver a conceder permiso.
* **No hay reconexión automática garantizada.** Si se desconecta el
  cable, hay que volver a elegir el puerto; el navegador no abre puertos
  en segundo plano.
* **No se delega el flujo XON/XOFF al driver.** Se usa
  `flowControl: "none"` y el emulador interpreta `11h`/`13h`, igual que en
  COM.
* **Depende del driver de Windows.** Sin driver no hay puerto; el usuario
  debe instalarlo y comprobarlo en el Administrador de dispositivos.
* **No sirve para un host remoto.** Web Serial es local al equipo donde
  corre el navegador. Para un puerto en otra máquina se usa WebSocket.
* **El navegador puede pedir confirmación al cerrar o recargar.** Es
  normal; no se debe prometer persistencia total.

#### Cuándo usar Web Serial y cuándo WebSocket

| Criterio | WebSocket + nodo remoto | Web Serial |
|---|---|---|
| Puente necesario | No siempre: otro emulador o ComBridge | **No** |
| Navegador | Chromium y Firefox | **Solo Chrome/Edge** |
| `file://` | Poco fiable | **No** |
| Contexto seguro | No para `ws://` desde HTTP; sí para `wss://` | **Sí** (`localhost` o HTTPS) |
| Puerto en otra máquina | **Sí** | No |
| Lista de puertos | La da el nodo | Diálogo del navegador |
| Registro y reconexión | En el nodo | En la página |
| Varios clientes | Según el nodo (uno recomendado) | Un puerto, una página |
| Driver en | El nodo remoto | El equipo del navegador |
| Ideal para | Red, host remoto, Firefox, registro central | Uso local sin instalar nada más, Chrome/Edge |

**Recomendación:** ofrecer **WebSocket como camino principal** cuando se
quiera red o un host remoto, y **Web Serial como camino local sin
ComBridge** cuando el usuario tenga Chrome/Edge y pueda servir la página
por `localhost`. La web debe detectar si `navigator.serial` existe y
explicar el motivo si no está disponible.

### 8.4. Protocolo WebSocket

Mensajes JSON, versión 1. Los datos binarios viajan en base64.

Cliente → host:

```json
{"v":1,"type":"hello","token":"...","client":"webemu"}
{"v":1,"type":"open","port":"COM3","baud":9600,"bytesize":8,"parity":"N","stopbits":1}
{"v":1,"type":"tx","data":"G0E="}
{"v":1,"type":"pause","paused":true}
{"v":1,"type":"close"}
{"v":1,"type":"ping","id":7}
```

Host → cliente:

```json
{"v":1,"type":"hello","ok":true,"bridge":"1.0","ports":["COM3"]}
{"v":1,"type":"status","state":"open","port":"COM3","baud":9600}
{"v":1,"type":"rx","data":"SG9sYQ0K"}
{"v":1,"type":"error","code":"PORT_BUSY","message":"COM3 ocupado"}
{"v":1,"type":"pong","id":7}
{"v":1,"type":"log","direction":"tx","data":"G0E="}
```

Reglas:

* tamaño máximo de trama: 64 KiB;
* `tx` y `rx` son transparentes: no se traduce Latin-1, KOI-7 ni UTF-8;
* el nodo reenvía XON/XOFF como bytes normales y además los usa para
  pausar el flujo host → terminal;
* si el cliente se desconecta, el nodo libera la línea; si es un ComBridge,
  cierra el COM, y si es otro emulador, no reinicia su terminal;
* si la línea falla, el nodo informa y no cierra la página;
* `open` es opcional si el nodo ya está configurado con un puerto fijo;
* el campo `bridge` de `hello` identifica el nodo; puede ser un emulador o
  un ComBridge;
* el token y el TLS son opcionales en local y recomendables en red.

### 8.5. Comportamiento del panel

* Al conectar, el panel pide abrir la línea al nodo o al navegador.
* Los bytes `rx` se entregan a `vm.rxQueue()` o `vm.sendAsync()`,
  respetando la pausa por XOFF.
* Los nuevos bytes de `vm.uartTx` se envían al transporte como `tx`.
* El panel detecta XOFF/XON en `vm.uartTx` y manda `pause` al puente.
* El eco local se desactiva al conectar y se restaura al desconectar.
* El panel no se conecta solo al cargar la página.
* Si el transporte no está, muestra un error y la página sigue
  funcionando con el host virtual.

El código del panel puede vivir en `ui.js` (tiene acceso a `vm`) o en un
módulo `comunicaciones.js` que el build incruste. En ambos casos,
`emu.js` no cambia.

### 8.6. Autocontención y seguridad

* Sin transporte, la página no hace ninguna petición de red.
* El panel solo se activa a petición del usuario.
* No se añaden CDN, fuentes ni imágenes externas.
* El nodo WebSocket (emulador o ComBridge) escucha solo en `127.0.0.1` por
  defecto.
* Para red, el usuario debe habilitar explícitamente una interfaz, un token
  y, si hace falta, TLS.
* Validación de origen: `null` (`file://`) o el origen HTTP local.
* Los registros no se envían a Internet.
* Web Serial exige permiso del usuario y contexto seguro; no hay acceso
  silencioso al puerto.

---

## 9. Control de flujo, bytes y eco

### 9.1. Host → terminal

1. El transporte entrega bytes a una cola acotada.
2. Si la terminal no está en XOFF y `len(vm.uart_rx) < 8`, se entrega un
   lote pequeño con `send_async()`.
3. `vm.pump()` deja que el BIOS los consuma y los muestre.
4. Si la terminal envía XOFF, el adaptador deja de entregar.
5. Si el XON se pierde, a los 0,6 s y con `KB_COUNT < 12`, reanuda.

### 9.2. Terminal → host

1. El BIOS escribe en la UART; el núcleo añade el byte a `uart_tx`.
2. El adaptador lee solo los bytes nuevos (índice propio).
3. Los escribe en el transporte, incluidos XON/XOFF y secuencias ESC.
4. Si el transporte no puede escribir, encola y avisa; no bloquea el
   núcleo.

### 9.3. XON/XOFF

| Evento | Dirección | Acción del adaptador |
|---|---|---|
| Terminal envía `13h` (XOFF) | terminal → host | Pausa host → terminal; reenvía `13h`. |
| Terminal envía `11h` (XON) | terminal → host | Reanuda host → terminal; reenvía `11h`. |
| Host/transporte envía `13h` | host → terminal | Lo pasa a la terminal; no pausa su propia lectura. |
| Host/transporte envía `11h` | host → terminal | Lo pasa a la terminal. |
| `len(vm.uart_rx) >= 8` | interno | Espera antes de entregar más. |
| XON perdido > 0,6 s y `KB_COUNT < 12` | interno | Reanuda por seguridad. |

Los umbrales históricos del BIOS (XOFF en 44, XON en 10) no se cambian.

### 9.4. Buffers y rendimiento

El buffer de teclado del BIOS es de 51 bytes y el XOFF se dispara en 44.
El adaptador no debe inundarlo.

* 9600 baudios en 8N1 = **960 B/s**.
* La GUI actual entrega 4 bytes por tick de 16 ms (≈250 B/s), insuficiente
  para 9600.
* El plan usa un tick de **8 ms** con **20.000 ciclos** y hasta **8 bytes**
  por tick, lo que da una capacidad de ~1000 B/s, suficiente para 9600.
* El dibujo puede seguir a 60 Hz; el latido de comunicación es el de 8 ms.
* A 4800 baudios (480 B/s) hay margen de sobra.
* No se planifican 19200 ni 115200.
* Si la cola se llena, se deja de leer del transporte hasta que haya
  espacio y se registra la pausa; no se descartan bytes en silencio.

### 9.5. Eco

La terminal no dibuja lo que teclea: envía a la UART y espera el eco del
host. Si se conecta un host real que ya hace eco, el eco local del
emulador produciría caracteres duplicados. Por eso:

* al conectar un transporte, `host_echo` se desactiva por defecto;
* el usuario puede activarlo si su dispositivo no hace eco;
* al desconectar se restaura el valor anterior;
* el panel muestra una advertencia clara.

### 9.6. Caracteres y binarios

* El adaptador es transparente: no convierte Latin-1, KOI-7 ni UTF-8.
* Los bytes altos se entregan tal cual; la representación en pantalla
  depende del banco de caracteres y del BIOS, como en el hardware.
* Las secuencias ESC del dispositivo se pasan sin interpretar; el BIOS
  decide qué hacer con ellas.

---

## 10. Pruebas y aceptación

### 10.1. Pruebas unitarias

* Transporte falso en memoria: inyectar bytes y comprobar que llegan a
  `uart_rx` y a la pantalla.
* Leer `uart_tx` y comprobar que salen al transporte falso.
* XOFF/XON: pausa, reanudación y recuperación tras XON perdido.
* Transparencia de los 256 valores de byte.
* Cierre y reapertura sin reiniciar la terminal.
* Protocolo WebSocket: mensajes válidos, inválidos, token incorrecto,
  trama demasiado grande y base64 corrupto.
* Reconexión y timeout.
* Selección de transporte y validación de parámetros (9600 como máximo).

### 10.2. Pruebas de integración

* Par de puertos virtuales (`com0com` en Windows) con un terminal serie
  externo (PuTTY/Tera Term).
* Adaptador USB-serie y cable null-modem o loopback.
* Envío de texto, CR/LF, BS, TAB, flechas y secuencias ESC.
* Pegado grande (10 KB) a 9600 y 4800.
* Prueba de eco con y sin host que devuelve.
* Desconexión y reconexión del cable.
* WebSocket local y WebSocket entre dos equipos de la red.
* Web Serial en Chrome/Edge con un adaptador USB-serie real, servido por
  `http://localhost`.
* Prueba de 10 minutos con tráfico continuo.

Estado: COM virtual `loop://`, WebSocket local contra ComBridge y Web Serial
simulado verificados. Los puntos que exigen adaptador físico, cable
null-modem o un segundo equipo de red quedan pendientes.

### 10.3. Regresión

* `python verificar_emulador.py` → **49 OK, 0 fallos**.
* `python probar_comunicaciones.py` → **34 OK, 0 fallos** (base64, URI,
  COM `loop://`, WebSocket cliente/servidor, token y exclusividad).
* `python probar_puente.py` → **6 OK, 0 fallos** (HTML servido, WebSocket y
  eco del COM virtual, token incorrecto).
* `node herramientas/probar_core.js`, `probar_pruebas.js`,
  `probar_teclado.js` → **49 OK, 0 fallos · teclado latino OK**.
* `node herramientas/probar_comunicaciones.js` → **42 OK, 0 fallos**
  (base64, URL, WebSocket falso y Web Serial simulado).
* Navegador: 68 teclas, sin desbordes, sin errores de consola; conexión
  WebSocket contra ComBridge `loop://`, TX/RX y eco automático.
* Auditoría de autocontención del HTML `_5`.
* `_4` conserva su tamaño y SHA-256; `emu.js`, el BIOS y las ROM no
  cambiaron.

### 10.4. Rendimiento

| Métrica | Objetivo |
|---|---|
| Latencia local | < 100 ms. |
| Throughput a 9600 | ≥ 90 % de 960 B/s. |
| Throughput a 4800 | ≥ 90 % de 480 B/s. |
| Pérdida de bytes | 0 en prueba de 10 minutos. |
| CPU del adaptador | < 10 % de un núcleo moderno. |
| Memoria | Estable; vigilar el crecimiento de `uart_tx`. |

### 10.5. Matriz de aceptación

| ID | Requisito | Fase | Prueba |
|---|---|---|---|
| A1 | COM → pantalla en Python | F1/F2 | Texto recibido y visible. |
| A2 | Teclas → COM en Python | F1/F2 | `q`, Enter, BS y flechas llegan al otro extremo. |
| A3 | WebSocket → pantalla en Python | F1/F2 | Texto recibido desde un nodo local. |
| A4 | Teclas → WebSocket en Python | F1/F2 | Mismos bytes que en COM. |
| A5 | Selector COM/WebSocket en la GUI | F2 | Cambio de transporte y conexión/desconexión. |
| A6 | Pestaña integrada, sin GUI separada | F2 | Cuarta pestaña en `emu_gui.py`; no existe `emu_gui_com.py`. |
| A7 | Núcleo Python intacto | F1–F2 | Diff vacío + 49 OK. |
| A8 | WebSocket → canvas en web | F3 | Texto recibido y visible. |
| A9 | Teclas → WebSocket en web | F3 | Mismos bytes que en Python. |
| A10 | Web Serial → canvas | F4 | Texto recibido en Chrome/Edge con USB-serie. |
| A11 | Teclas → Web Serial | F4 | Mismos bytes que en COM. |
| A12 | Web sin transporte sigue sola | F4 | Abrir el HTML sin puente y usar el host virtual. |
| A13 | Sin recursos externos | F4 | Auditoría de autocontención. |
| A14 | 9600 máximo validado | F1–F4 | Throughput y parámetros limitados. |
| A15 | Versión `_5` publicada | F5 | Archivo, SHA y manifiesto. |
| A16 | Documentación y paquete | F5 | Enlaces, checksums y guía. |

Estado tras la entrega: A1–A9 y A12–A16 verificados con COM virtual
`loop://`, WebSocket local y Web Serial simulado. A1–A2 usan el puerto
virtual, no un COM físico. **A10–A11** (Web Serial con adaptador USB-serie
real) y la prueba entre dos equipos de la red quedan pendientes de hardware.

---

## 11. Fases, entregables y estimación

| Fase | Duración | Entregable | Puerta de aceptación |
|---|---:|---|---|
| **F0. Línea base y versionado** | 0,5 día | Manifiesto de `_1`–`_4`, reglas de nombres, referencias | `_1`–`_3` registradas; `_4` congelada; nombres y SHA listos. |
| **F1. Transporte Python** | 2–3 días | `comunicaciones.py`, COM + WebSocket, pruebas | Loopback y WebSocket local OK; 49 OK; sin cambios en el núcleo. |
| **F2. Pestaña Comunicaciones** | 2–3 días | Pestaña en `emu_gui.py`, latido de 8 ms, guía | Enviar/recibir por COM y WS; selector; XON/XOFF; eco. |
| **F3. Nodo WebSocket + panel web** | 3–4 días | `puente_com.py`, protocolo, `--serve`, panel WS | WebSocket → canvas y teclas → WS; web sin transporte intacta. |
| **F4. Web Serial** | 2–3 días | Panel Web Serial, detección de soporte, guía | Chrome/Edge + USB-serie; sin ComBridge; `file://` explicado. |
| **F5. Endurecimiento y entrega** | 2–3 días | `CIDmulatorCID7205_5.html`, docs, paquete, informe | Matriz A1–A16 (A10–A11 pendientes de hardware); 49 OK; enlaces y checksums. |

Total orientativo: **11–16 días laborables** de una persona, sin contar la
espera de hardware o la confirmación del cableado físico.

Estado: F0–F5 completadas. La secuencia se respetó: primero Python
(F1–F2), después web (F3–F4). Queda la validación física de A10–A11 y la
prueba entre dos equipos de la red.

---

## 12. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|---|---|---|
| El navegador no puede abrir un COM directamente | Alto | Web Serial para local; WebSocket + nodo remoto para red. |
| Web Serial no está en Firefox/Safari | Medio | Detectar `navigator.serial` y explicar; ofrecer WebSocket. |
| `file://` bloquea Web Serial y puede bloquear WebSocket | Alto | Servir por `localhost` o usar `--serve`; documentar. |
| Contenido mixto `ws://` en página HTTPS | Medio | Usar `wss://` o servir la página por HTTP local. |
| Exponer un nodo WebSocket a la red | Alto | Escucha local por defecto; token, TLS y firewall si se abre. |
| Puerto COM ocupado o inexistente | Medio | Mensaje claro; reintentar; no reiniciar la terminal. |
| Driver USB-serie ausente | Medio | Guía de instalación y comprobación en Windows. |
| Cable DTE/DCE incorrecto | Medio | Guía de cable null-modem y prueba de loopback. |
| Velocidad superior a 9600 | Bajo | Lista limitada a 9600; validación en servidor y cliente. |
| Pérdida de XON | Bajo | Red de seguridad de 0,6 s y `KB_COUNT < 12`. |
| Doble eco | Medio | Eco local desactivado al conectar; restaurar al desconectar. |
| Desbordamiento del buffer | Alto | Lotes pequeños, `len(vm.uart_rx) < 8`, XON/XOFF. |
| Crecimiento de `uart_tx` | Bajo | Sesiones acotadas; vigilar memoria; no limpiar el núcleo. |
| Otro proceso local se conecta al nodo | Medio | Token, `127.0.0.1`, validación de origen. |
| Varios clientes compiten por el nodo | Medio | Un cliente por nodo; el nodo rechaza el segundo. |
| Deriva entre `_1`–`_5` y documentos | Medio | Manifiesto y regla de no sobrescribir. |
| Dependencias opcionales ausentes | Bajo | `pyserial`/`websockets` solo para el adaptador; mensaje de instalación. |
| Diferencias con la S2 física real | Medio | Documentar que el adaptador es del lado PC; la interfaz física es otro proyecto. |

---

## 13. Versionado y entrega

### 13.1. Regla de nombres

* Formato: `CIDmulatorCID7205_N.html`.
* `N` empieza en `1` y se incrementa en cada versión publicada.
* Nunca se sobrescribe una versión anterior.
* Un cambio solo de documentación no genera un HTML nuevo.
* Un cambio en la UI o en el panel de comunicaciones sí genera una versión
  nueva.

### 13.2. Versiones

| Versión | Estado | Contenido |
|---|---|---|
| `CIDmulatorCID7205_1.html` | Publicada, congelada | Base histórica, sin corrección de teclado ni comunicaciones. |
| `CIDmulatorCID7205_2.html` | Publicada, congelada | Corrección del teclado latino; sin comunicaciones. |
| `CIDmulatorCID7205_3.html` | Publicada, anterior | Aspecto de Ctrl, Shift y Lock; texto de Ayuda ajustado; sin comunicaciones. |
| `CIDmulatorCID7205_4.html` | Publicada, congelada | Panel lateral reorganizado; sin comunicaciones. |
| `CIDmulatorCID7205_5.html` | Publicada, actual | Panel WebSocket + Web Serial; nodos emulador/ComBridge; guía. |
| `CIDmulatorCID7205_6.html` | Reservada | Correcciones del adaptador web. |

`CIDmulatorCID7205.html` (sin número) queda como copia heredada y no debe
publicarse como versión nueva. `CM7213.html` sigue siendo el nombre interno
que genera `construir.py`; se copia al nombre versionado y se audita antes
de publicar.

### 13.3. Manifiesto

Cada versión debe registrar:

* nombre del archivo;
* fecha;
* tamaño en bytes;
* SHA-256;
* hashes de las ROM;
* funciones incluidas (COM/WebSocket/Web Serial sí/no);
* pruebas ejecutadas;
* incidencias conocidas.

Manifiesto de `_5`:

```text
CIDmulatorCID7205_5.html  284.467 bytes
SHA-256                   34C54CABBFCD1AF6D79576828CBDB8FF6BC8112F693F8BD9437692233C4D0835
ROM 95                    CE1382DC094BF919577DD7E21803BE1B4DE0961BF392E35113F8A004832CF04E
ROM G                     D7716F2F05BFDA31C5888F902521217655F7042AEEE679A7DB77C0E6B778E4B8
Funciones                 WebSocket + Web Serial (sin COM directo en el navegador)
Pruebas                   Núcleo 49 + web 42; Python 49 + transporte 34; ComBridge 6
Pendiente                 Web Serial con USB-serie físico; enlace entre dos equipos
```

### 13.4. Paquete y documentación

Documentación actualizada en esta entrega:

* `webemu_cm7213/README.md` y `PLAN_TRABAJO.md`;
* `docs/08_emulacion_y_verificacion.md`, `docs/11_puerto_com_adaptador.md`
  y `docs/README.md`;
* `webemu_cm7213/ANALISIS_FACTIBILIDAD.md`.

El paquete se regeneró el 29 de noviembre de 2026 con `empaquetar.py`:
incluye la capa de transporte Python, el modo servidor del emulador y
ComBridge como componentes opcionales, con instrucciones separadas para
COM, WebSocket y Web Serial. `LEEME.md`, `INVENTARIO.txt`,
`CHECKSUMS.sha256` y los registros `verificacion*.txt` se actualizaron en
esa misma ejecución; las suites dieron 49 + 34 + 6 OK, 0 fallos.
`docs/10_manual_usuario.md` sigue describiendo el terminal histórico y no
detalla las comunicaciones externas.

---

## 14. Decisiones y respuestas

Estas fueron las cuestiones planteadas antes de implementar. Todas están
cerradas salvo la confirmación física del cable/DTE-DCE (P12).

| # | Pregunta | Propuesta | Motivo |
|---|---|---|---|
| P1 | En Python, ¿el modo WebSocket es **cliente**, **servidor** o ambos? El usuario aclara que el WebSocket comunica con un host por Ethernet y que ese host puede ser otro emulador, que a su vez puede usar COM o red. | Ambos, con selector Cliente/Servidor | Permite emulador↔emulador, emulador↔ComBridge y cadenas de nodos. |
| P1b | Si un emulador actúa como servidor y además usa COM, ¿se permite el modo puerta COM↔WebSocket o se mantiene un solo transporte activo? | Un solo transporte; para puerta, usar ComBridge | Evita ambigüedad con la exclusividad acordada. |
| P2 | ¿Qué protocolo usa el WebSocket: JSON v1 con base64, binario transparente o un servicio existente? | JSON v1 con base64 | Ya está definido y es fácil de depurar. |
| P3 | ¿COM y WebSocket pueden estar activos a la vez o son excluyentes? | Excluyentes | Evita dos hosts compitiendo por la misma UART. |
| P4 | ¿Web Serial es un transporte seleccionable o solo un respaldo automático? | Seleccionable | El usuario decide y ve qué está usando. |
| P5 | ¿La velocidad es fija en 9600 o seleccionable hasta 9600? | Seleccionable 300–9600, por defecto 9600 | Cubre equipos lentos sin superar el máximo. |
| P6 | ¿La lógica de transporte va en `comunicaciones.py` o toda dentro de `emu_gui.py`? | Módulo auxiliar, misma aplicación | Permite pruebas sin Tkinter; no es una GUI separada. |
| P7 | ¿Se aceptan opciones de línea de comandos para preseleccionar COM/WS? | Sí, opcionales | Comodidad; la pestaña sigue siendo la vía principal. |
| P8 | ¿El eco local se desactiva al conectar y se restaura al desconectar? | Sí | Evita doble eco sin perder la preferencia. |
| P9 | ¿El ComBridge debe servir la página (`--serve`) o se sirve aparte? | Sí, `--serve` opcional | Resuelve `file://` y el contexto seguro. |
| P10 | ¿Se permite más de un cliente WebSocket por puerto? | Uno | El puerto serie es exclusivo. |
| P11 | ¿El alcance de red es solo LAN o también Internet? | LAN; Internet solo con TLS y token | Seguridad. |
| P12 | ¿Qué dispositivo y cable hay al otro extremo? ¿DTE o DCE? | Pendiente de confirmar | Determina null-modem y pinout. |
| P13 | ¿Se necesita un modo sin ventana para automatización? | No por ahora; pruebas con transporte falso | El requisito es la GUI integrada. |
| P14 | ¿El puerto y la ruta por defecto son `8766` y `/com`? | Sí | Valores ya usados en el plan anterior. |
| P15 | ¿Se mantiene el nombre `puente_com.py` o se cambia a `com_bridge.py`? | `puente_com.py` | Continuidad con la documentación. |

Respuestas confirmadas el 28 de noviembre de 2026: P1 (cliente y servidor
con selector), P1b (un solo transporte; puerta solo con ComBridge), P2
(JSON v1 con base64), P3 (un transporte a la vez), P4 (Web Serial
seleccionable), P5 (300–9600, por defecto 9600), P6 (GUI + módulo
auxiliar), P7 (CLI opcional), P8 (eco desactivado y restaurado), P9
(`--serve`), P10 (un cliente), P11 (LAN con token y TLS), P13 (sin modo
sin ventana), P14 (`8766` y `/com`), P15 (`puente_com.py`). P12 queda
pendiente de confirmar el adaptador y el cable físicos.

---

## 15. Entregables

### 15.1. Esta entrega

* `emu_cm7213/comunicaciones.py`: COM y WebSocket cliente/servidor.
* `emu_cm7213/emu_gui.py`: pestaña Comunicaciones integrada.
* `emu_cm7213/puente_com.py`: ComBridge COM↔WebSocket y servidor HTML.
* `emu_cm7213/probar_comunicaciones.py` y `probar_puente.py`.
* `webemu_cm7213/CIDmulatorCID7205_5.html`: WebSocket + Web Serial.
* `webemu_cm7213/fuentes/comunicaciones.js` y pruebas Node.
* Documentación actualizada: README, plan, docs/08, docs/11, docs/README y
  análisis de factibilidad.
* Ningún cambio en el núcleo Python, `emu.js`, el BIOS ni las ROM.

### 15.2. Pendiente

* Validar Web Serial con un adaptador USB-serie físico en Chrome/Edge.
* Probar WebSocket entre dos equipos de la red y con un COM real.
* Confirmar el cable null-modem/DTE-DCE del equipo de destino.
* Regenerar el paquete general y el manifiesto con `_5`.

---

## 16. Anexos

### A. Comandos

```bat
:: Python, COM local
python emu_gui.py --com COM3 --baud 9600 --connect

:: Python, WebSocket a otro emulador o ComBridge
python emu_gui.py --ws ws://192.168.1.50:8766/com --token clave --connect

:: Python como servidor WebSocket
python emu_gui.py --ws-server 0.0.0.0:8766/com --token clave --connect

:: ComBridge con COM local y página servida
python puente_com.py --port COM3 --baud 9600 --serve --open

:: ComBridge para red (solo si se necesita)
python puente_com.py --port COM3 --baud 9600 --host 0.0.0.0 --token clave

:: Listar puertos COM
python puente_com.py --list-ports
```

### B. Cable null-modem (DB-9)

```text
PC / adaptador            Dispositivo
TXD  3  ────────────────  2 RXD
RXD  2  ────────────────  3 TXD
GND  5  ────────────────  5 GND
```

Si el dispositivo es DCE, puede bastar un cable directo. Verificar siempre
con un loopback y con la documentación del equipo. La interfaz física S2
de la CID-7205 (RS-232 o lazo de corriente) no está confirmada; este plan
se refiere al puerto serie de la PC, no a conectar directamente la terminal
física.

### C. Lista de comprobación para Web Serial

1. ¿Chrome o Edge de escritorio actualizado?
2. ¿La página se sirve por `http://localhost` o HTTPS?
3. ¿El adaptador USB-serie aparece en el Administrador de dispositivos?
4. ¿Otro programa tiene el puerto abierto?
5. ¿Se seleccionó el puerto en el diálogo del navegador?
6. ¿La velocidad es 9600 o menor?
7. ¿El otro extremo está conectado y configurado?
8. ¿Se probó con un cable loopback?

### D. Glosario

* **Adaptador:** capa externa que conecta el transporte con la línea
  histórica.
* **ComBridge / puente:** proceso que traduce COM ↔ WebSocket.
* **Nodo:** emulador, ComBridge u host compatible que expone o consume la
  línea serie por WebSocket.
* **COM:** puerto serie local de Windows.
* **WebSocket:** canal TCP bidireccional entre la página o la GUI y un
  nodo; transporta el flujo TX/RX de la terminal.
* **Web Serial:** API del navegador para abrir un puerto serie local.
* **DTE/DCE:** equipos terminales de datos / equipos de comunicación.
* **XON/XOFF:** control de flujo por software (`11h`/`13h`).
* **Loopback:** prueba que devuelve lo transmitido sin hardware externo.
* **Null-modem:** cable cruzado para conectar dos DTE.
