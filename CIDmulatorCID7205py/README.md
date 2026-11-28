# Emulador CID-7205 / SM-7213 (Python)

Esta carpeta reúne el emulador Python de la videoterminal **CID-7205 /
SM-7213** y todo lo necesario para ejecutarlo y verificarlo sin depender
del resto del árbol de análisis.

## Contenido

| Archivo | Función |
|---|---|
| `emu_cm7213.py` | Núcleo: Z80, memoria, puertos, 8275, 8279, 8251, 8255, chargen, teclado, UART y video. |
| `emu_gui.py` | Interfaz Tkinter: pantalla, teclado del PC, entrada de texto, registros, capturas y vista de conjuntos. |
| `verificar_emulador.py` | Suite de regresión de **49 comprobaciones**. |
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
* Paquetes `z80` y `Pillow`:

```bat
pip install z80 pillow
```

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

## Qué modela

* CPU Z80 y BIOS real.
* RAM de 2 KB, VRAM de 24×80 y tabla de punteros de fila.
* CRTC 8275 (comandos `00h`/`80h`, cursor, filas sucias).
* Controlador de teclado 8279 (FIFO, código de 6 bits + Shift/Ctrl).
* UART 8251 (RX/TX, estados, modos `4Eh`/`5Ah`/`7Ah`, XON/XOFF).
* PPI 8255 (palabra `95h`, BSR, strap de variante, impresora).
* Video 640×240/288, entrelazado a 640×480/576, dos bancos.
* Teclado reducido de 64 posiciones, con sus teclas especiales.
* Eco del host (loopback) activado por defecto en la GUI.

## Limitaciones conocidas

No es ciclo-exacto. La temporización del 8275 es un modelo (90 caracteres
por línea); el HRTC exacto está pendiente. La impresora siempre está
lista. No se modelan los 7 colores ni el teclado completo de la 7221/7300.
La función física de `PC4`, `PC6`, `PC7` y de los LEDs `ALARM`/`ENLACE`
no está confirmada. Véase `docs/08_emulacion_y_verificacion.md`.

## Relación con el resto del proyecto

* `../docs/` — documentación técnica y manual del usuario.
* `../webemu_cm7213/README.md` — emulador web autocontenido y su guía.
* `../webemu_cm7213/ANALISIS_FACTIBILIDAD.md` — análisis y plan del
  emulador web.
* `../empaquetar.py` — genera el paquete final junto a los binarios.

Esta carpeta es la copia autocontenida del emulador Python. El paquete final
la incluye tal cual, con sus propios binarios, listado, anexos y fuentes, de
modo que se puede copiar fuera del árbol de análisis y seguir funcionando.
