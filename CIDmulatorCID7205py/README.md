# Emulador CID-7205 / SM-7213 (Python)

Esta carpeta reúne el emulador Python de la videoterminal **CID-7205 /
SM-7213** y todo lo necesario para ejecutarlo y verificarlo sin depender
del resto del árbol de análisis.

## Contenido

| Archivo | Función |
|---|---|
| `emu_cm7213.py` | Núcleo: Z80, memoria, puertos, 8275, 8279, 8251, 8255, chargen, teclado, UART y video. |
| `emu_gui.py` | Interfaz Tkinter: pantalla, teclado del PC, entrada de texto, registros, capturas, vista de conjuntos y pestaña **Comunicaciones**. |
| `comunicaciones.py` | Transporte COM/WebSocket, protocolo JSON v1, estados, exclusividad y contadores. |
| `puente_com.py` | ComBridge COM↔WebSocket y servidor HTML opcional. |
| `verificar_emulador.py` | Suite de regresión de **49 comprobaciones**. |
| `probar_comunicaciones.py` | **34 comprobaciones** del transporte Python. |
| `probar_puente.py` | **6 comprobaciones** del ComBridge y del HTML servido. |
| `emu_test.py` | Pruebas auxiliares del núcleo. |
| `2716_95.BIN` | BIOS original de 2 KB (`0000h-07FFh`). |
| `2716_G.BIN` | Generador de caracteres original de 2 KB (dos bancos de 128 glifos). |
| `2716_95.lst` | Listado anotado del BIOS. |
| `cm7213_symbols.inc` | Símbolos usados por el listado. |
| `capturar_conjuntos.py` | Genera la captura de los dos bancos. |
| `capturar_registros.py` | Genera la captura de la pestaña Registros. |
| `anexos/` | Tablas de teclado, volcados de chargen y renders de los bancos. |
| `fuentes/` | Datasheets del 8275 y desensamblado en bruto. |

## Requisitos

* Python 3.8 o superior.
* Tkinter (incluido en la instalación estándar de Python en Windows).
* Paquetes `z80` y `Pillow`; para comunicaciones, `pyserial` y `websockets`:

```bat
pip install z80 pillow pyserial websockets
```

`pyserial` y `websockets` son opcionales: el emulador base funciona sin
ellos.

## Cómo ejecutar

Desde esta carpeta:

```bat
python emu_gui.py
```

Variante cirílica:

```bat
python emu_gui.py --variant cyrillic
```

Demostración headless con captura PNG:

```bat
python emu_cm7213.py --png salida.png
```

Verificación:

```bat
python verificar_emulador.py
```

Resultado esperado:

```text
Resultado: 49 OK, 0 fallos
```

## Comunicaciones (COM y WebSocket)

La pestaña **Comunicaciones** de la GUI integra el enlace externo sin
modificar el núcleo, la BIOS ni la ROM. Hay un solo transporte activo:

* **COM**: puerto serie de Windows con `pyserial`, 8N1, XON/XOFF manual y
  velocidad seleccionable entre 300 y 9600 baudios (9600 por defecto).
* **WebSocket**: cliente o servidor, con protocolo JSON v1 y base64
  (`hello`, `tx`, `rx`, `ping`), token opcional y TLS opcional. Se admite un
  cliente por nodo.
* **Sin conexión**: comportamiento histórico, con el eco local del host.

Al conectar se desactiva el eco local y al desconectar se restaura. Para el
cable físico se necesita un adaptador USB-serie y un cable **null-modem**
(cruzado) hacia el otro extremo.

Preselección desde la línea de comandos:

```bat
python emu_gui.py --com COM3 --baud 9600 --connect
python emu_gui.py --ws ws://192.168.1.20:8766/com --connect
python emu_gui.py --ws-server 0.0.0.0:8766/com --connect
python emu_gui.py --ws ws://192.168.1.20:8766/com --token secreto --connect
```

`--com` y `--ws`/`--ws-server` son excluyentes. `--connect` es opcional: sin
él, el transporte queda preseleccionado y se conecta con el botón de la
pestaña.

### ComBridge COM↔WebSocket

`puente_com.py` publica un puerto COM como WebSocket para que la web `_5` o
la GUI Python se conecten sin adaptador local:

```bat
python puente_com.py --list-ports
python puente_com.py --port COM3 --baud 9600
python puente_com.py --port COM3 --serve --open
```

Por defecto escucha en `ws://127.0.0.1:8766/com`; `--serve` sirve además el
HTML del emulador en el mismo puerto, lo que da a Web Serial un contexto
seguro (`http://127.0.0.1`). El puente solo transporta bytes y admite un
cliente por puerto serie.

En la web `_5`, la pestaña **Comunicaciones** ofrece **WebSocket**,
**Web Serial** y **Sin conexión**. Web Serial requiere Chrome o Edge y un
contexto seguro (`http://localhost` o HTTPS); no funciona desde `file://`.

Pruebas específicas:

```bat
python probar_comunicaciones.py
python probar_puente.py
```

Resultados esperados: **34 OK, 0 fallos** y **6 OK, 0 fallos**.

## Qué modela

* CPU Z80 y BIOS real.
* RAM de 2 KB, VRAM de 24×80 y tabla de punteros de fila.
* CRTC 8275 (comandos `00h`/`80h`, cursor, filas sucias).
* Controlador de teclado 8279 (FIFO, código de 6 bits + Shift/Ctrl).
* UART 8251 (RX/TX, estados, modos `4Eh`/`5Ah`/`7Ah`, XON/XOFF).
* PPI 8255 (palabra `95h`, BSR, strap de variante, impresora).
* Video 640×240/288, entrelazado a 640×480/576, dos bancos.
* Teclado reducido de 64 posiciones, con sus teclas especiales.
* Eco del host (loopback) activado por defecto en la GUI; se desactiva
  mientras hay un transporte COM/WebSocket conectado.

## Limitaciones conocidas

No es ciclo-exacto. La temporización del 8275 es un modelo (90 caracteres
por línea); el HRTC exacto está pendiente. La impresora siempre está
lista. No se modelan los 7 colores ni el teclado completo de la 7221/7300.
La función física de `PC4`, `PC6`, `PC7` y de los LEDs `ALARM`/`ENLACE`
no está confirmada. La validación con adaptador USB-serie físico, cable
null-modem y enlace WebSocket entre dos equipos sigue pendiente de hardware;
las pruebas automáticas usan puertos simulados y `loop://`. Véase
`../docs/08_emulacion_y_verificacion.md` y
`../docs/11_puerto_com_adaptador.md`.

## Relación con el resto del proyecto

* `../docs/` — documentación técnica y manual del usuario.
* `../webemu_cm7213/README.md` — emulador web autocontenido y su guía.
* `../webemu_cm7213/ANALISIS_FACTIBILIDAD.md` — análisis y plan del
  emulador web.
* `../empaquetar.py` — genera el paquete final junto a los binarios.

Esta carpeta es la copia autocontenida del emulador Python. El paquete final
la incluye tal cual, con sus propios binarios, listado, anexos y fuentes, de
modo que se puede copiar fuera del árbol de análisis y seguir funcionando.
