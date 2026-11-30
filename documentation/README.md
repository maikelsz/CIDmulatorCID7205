# CID-7205 — Documentación técnica de los dos EPROM de 2 KB

**Designación de exportación:** SM-7213 (en cirílico, `СМ-7213`; la
etiqueta de la carcasa dice `CM 7213`). **CID-7205** es el nombre cubano
de la terminal. En la nomenclatura cubana, `SM-7213` pertenece al
**SUMMCE** (Sistema Unificado de Mini-Máquinas Computadoras Electrónicas),
la forma cubana del **SM EVM** soviético. En esta documentación se usa
**CID-7205** como nombre principal y se cita `SM-7213` cuando se habla de
la designación de exportación o de los archivos y fotos que llevan ese
nombre.

> **CAME, COMECON, SUMCE y SUMMCE.** CAME es el **Consejo de Ayuda Mutua
> Económica**, la organización de cooperación económica de los países
> socialistas en las décadas de 1960, 1970 y 1980; en inglés se conoce
> como **COMECON** (*Council for Mutual Economic Assistance*).
>
> * **SUMCE** es la nomenclatura cubana del **ES EVM** (*Unified System
>   of Electronic Computing Machines*), el sistema unificado de máquinas
>   computadoras electrónicas del CAME, que incluía grandes máquinas
>   (mainframes), minicomputadoras y demás equipos. En inglés:
>   <https://en.wikipedia.org/wiki/ES_EVM>.
> * **SUMMCE** es la nomenclatura cubana del **SM EVM** (*System of
>   Small Computers*), el sistema unificado de **mini-máquinas**
>   computadoras electrónicas, compatible con PDP-11. Las dos `M` de
>   SUMMCE vienen de "Mini-Máquinas". En inglés:
>   <https://en.wikipedia.org/wiki/SM_EVM>.
>
> La numeración `SM-xxxx` (en cirílico `СМ-xxxx`) pertenece al **SM EVM /
> SUMMCE**; no es el nombre cubano del equipo.

**Estado:** documentación completa y revisada, basada en la ingeniería
inversa de los dos archivos de 2048 bytes, en los datos históricos del
CID 702 / CID 7220 y en las fotografías del ejemplar conservado.

**Objetivo:** conservar y explicar el hardware, el firmware, el repertorio de
caracteres, el teclado y el protocolo de la videoterminal cubana
**CID-7205** (designación SUMMCE / SM EVM **SM-7213**), y dejar una base
suficiente para escribir un emulador.

> Este conjunto de documentos distingue deliberadamente entre:
>
> * **Confirmado:** se deduce directamente del código o de los datos de las
>   EPROM.
> * **Muy probable:** encaja con el código, los circuitos integrados
>   conocidos y el contexto histórico, pero no está probado con el hardware.
> * **Hipótesis:** explicación razonable que necesita una verificación
>   física o documental.
>
> Las afirmaciones históricas de los catálogos (VT-100/VT-240, 7 colores,
> 11 comandos directos y 46 especiales, etc.) no deben confundirse con lo
> que implementa este BIOS de 2 KB. El firmware es mucho más pequeño y
> limitado que el de los modelos anteriores.

---

## 1. Archivos analizados

| Archivo | Tamaño | Función | CRC32 | MD5 |
|---|---:|---|---|---|
| `2716_95.BIN` | 2048 | BIOS / firmware del Z80, mapeado en `0000h-07FFh` | `55736AD5` | `0a3e1652053fd14e74abcce842bd00e6` |
| `2716_G.BIN` | 2048 | Generador de caracteres, dos bancos de 1 KB | `28ED9EBC` | `41195e7327b5d82c736e65c339ec39b2` |

Sumas adicionales:

| Archivo | SHA-1 | SHA-256 |
|---|---|---|
| `2716_95.BIN` | `b77f720f1b64b208dd6a5d4f9c9521d1284028e9` | `ce1382dc094bf919577dd7e21803be1b4de0961bf392e35113f8a004832cf04e` |
| `2716_G.BIN` | `f561136962a06a5dcb5a0436931d29e940155d24` | `d7716f2f05bfda31c5888f902521217655f7042aeee679a7db77c0e6b778e4b8` |

Los archivos originales están en:

```
C:\USER\download\Cuba_CM_7213.01\Cuba_CM_7213.01\2716_95.BIN
C:\USER\download\Cuba_CM_7213.01\Cuba_CM_7213.01\2716_G.BIN
```

Las fotografías del teclado están en:

```
C:\USER\download\Cuba_CM_7213.01\teclado1.jpg
C:\USER\download\Cuba_CM_7213.01\teclado3.jpg
C:\USER\download\Cuba_CM_7213.01\teclasdo2.jpg
C:\USER\download\Cuba_CM_7213.01\SM-7213.jpg      (caja completa)
C:\USER\download\Cuba_CM_7213.01\SM-7213_5.jpg    (placa sin caja)
C:\USER\download\Cuba_CM_7213.01\SM-7213_6.jpg    (conector azul)
```

Las copias usadas en esta documentación están en `docs/fotos/`:

| Archivo | Contenido |
|---|---|
| `teclado_reducido_caja.jpg` | Vista completa de la caja, con la tapa ciega sobre la zona de expansión y los LEDs bilingües. |
| `teclado_reducido_pcb.jpg` | Placa sin caja: se ven las 16 posiciones vacías en 4×4 y las dos posiciones inferiores, sin switches. |
| `conector_teclado.jpg` | Conector IDC azul y cable plano hacia la placa. |
| `expansion_4x4.jpg` | Ampliación de la zona de expansión no poblada. |
| `leds_alarm_enlace.jpg` | Ampliación de los LEDs `ALARM/ВНИМАНИЕ` y `ENLACE/СВЯЗЬ`. |
| `teclado_caja_completo.png` | Vista general del teclado con la carcasa. |
| `pcb_conector.png` | Detalle de la soldadura del conector en la placa. |
| `cid7300_teclado_completo.jpg` | CID 7300 en uso, con teclado de bloque completo; evidencia de la variante completa. |
| `cid7221_teclado_completo.jpg` | CID 7221 con teclado completo y bloque numérico/funciones. |
| `interior_etiquetado.png` | Vista trasera de la placa con las etiquetas corregidas (1-19, sin 15/20/21/22). |
| `interior_colorizado.jpg` | Colorización de la foto trasera en blanco y negro, con la geometría original. |

Diagramas generados con `make_diagrams.py`:

| Archivo | Contenido |
|---|---|
| `arquitectura_CM7213.png` | Diagrama de bloques: CPU, ROM, RAM, 8275, 8279, 8251, 8255, video y alimentación. |
| `mapa_memoria_CM7213.png` | Mapa general y detalle de la RAM baja. |
| `mapa_video_CM7213.png` | Cadena de video, temporización y celda 8×10 / 8×12. |
| `interfaz_8255_CM7213.png` | Reparto de PA, PB, PC y comandos BSR. |

Capturas del emulador:

| Archivo | Contenido |
|---|---|
| `captura_emulador.png` | Ventana completa de la GUI. |
| `captura_registros.png` | Pestaña Registros con TX, RX e impresora. |
| `captura_conjuntos.png` | Demo de los dos bancos de caracteres. |
| `captura_intro.png` | Pantalla de introducción de la demo. |
| `captura_pantalla.png` | Solo la pantalla lógica. |
| `pantalla_demo.png` | Pantalla generada por el núcleo headless. |

![Caja completa de la CID-7205 (SM-7213) con la tapa de expansión](fotos/teclado_reducido_caja.jpg)

![Placa del teclado sin caja: posiciones de expansión vacías](fotos/teclado_reducido_pcb.jpg)

![Conector IDC azul del teclado](fotos/conector_teclado.jpg)

![Interior de la CID-7205 con color aplicado a partir de la referencia](fotos/interior_colorizado.jpg)

![Vista trasera etiquetada del prototipo](fotos/interior_etiquetado.png)

---

## 2. Resumen ejecutivo

La **CID-7205** es una videoterminal alfanumérica cubana de la familia
CID 702 / CID 7220, desarrollada alrededor de **1981-1982** y lanzada
alrededor de **1984**. Su designación de exportación es **SM-7213**
(SUMMCE / SM EVM); la carcasa lleva la inscripción cirílica `CM 7213`. Es una versión
derivada y abaratada respecto de la CID 702 / SM-7203 y la CID 7220 /
SM-1611. El ejemplar analizado usa:

* **CPU:** Z80 o clon (el BIOS es código Z80 nativo). No se ha leído la
  serigrafía: son posibles el U880 de la RDA y los soviéticos KR1858VM1 /
  T34VM1, además de un Z80 original.
* **ROM de programa:** 2716 de 2 KB (`2716_95.BIN`), direcciones
  `0000h-07FFh`.
* **RAM:** 2 KB, direcciones `1000h-17FFh`; los primeros 128 bytes son
  variables, tabla de punteros de fila y buffer de teclado; los 1920 bytes
  restantes son la memoria de video (`1080h-17FFh`).
* **Controlador de video:** Intel 8275 o clon soviético KR580VG75. Pantalla
  de 80×24 caracteres, celda de 8×10 (60 Hz) o 8×12 (50 Hz), glifo de 8×8
  con área activa de 5×7. Ráster activo de 640×240 o 640×288.
* **Controlador de teclado:** Intel 8279 o clon KR580VV79, puertos
  `74h/75h`. Teclado matricial, FIFO de 8 teclas, Shift y Ctrl.
* **UART:** Intel 8251 o clon, puertos `5Ch/5Dh`. Interfaz serie S2;
  modos 8N1, 7E1 o 7O1 según dos straps.
* **Interfaz paralela:** Intel 8255 / KR580VV55A, puertos `6Ch-6Fh`.
  Puerto A = estado, puerto B = datos de impresora (grupo B en modo 1),
  puerto C = handshake de impresora y strap de variante. La interfaz IRPR
  comparte con toda probabilidad este mismo 8255 o su conector, aunque el
  BIOS solo implementa la salida a impresora.
* **Video:** compuesto y TTL RGB según el contexto histórico; el BIOS no
  genera atributos de color por carácter. El color, si existe, es una
  opción de hardware externa o de otra revisión de firmware.
* **Teclado:** variante cirílica ЙЦУКЕН con leyendas latinas JCUKEN; 32
  letras (sin Ё, con Ъ), dígitos, puntuación y teclas especiales. La variante
  fotografiada es **reducida**: la placa conserva las posiciones para 18
  teclas adicionales (matriz 4×4 más dos teclas debajo), pero **no están
  pobladas** y la carcasa cubre esa zona. No son teclas ocultas: son una
  previsión de expansión sin switches ni keycaps. La variante completa sí
  existió: las fotos de la CID 7221 y de la CID 7300 muestran teclados con
  bloque numérico/funciones.
* **Relojes:** 1,404 MHz de carácter, 11,232 MHz de punto, 15,6 kHz de
  línea, 60 Hz (Latino) o 50 Hz (Cirílico).

---

## 3. Hallazgos principales

### Confirmados por el código

1. El BIOS arranca en `0000h`, inicializa el 8255, el 8275, el 8279 y el
   8251, borra la RAM, prueba la RAM y entra en el bucle principal en
   `00D3h`.
2. La pantalla es de 80 columnas × 24 filas. La VRAM está en
   `1080h-17FFh`; la tabla de punteros de fila está en `1000h-1017h`.
3. Cada fila tiene 80 bytes y puede reubicarse dentro de la RAM de 2 KB
   mediante el puntero de fila. El bit 7 del puntero es el indicador de
   fila sucia; los 7 bits bajos codifican la dirección en unidades de 16
   bytes (`dirección = 1000h + ((ptr & 7Fh) << 4)`).
4. El 8275 se programa con `4Fh, 57h, 79h/7Bh, 4Ah`: 80 caracteres por
   fila, 24 filas, 10/12 líneas por fila, cursor de bloque a video inverso
   parpadeante, atributos de campo no transparentes y 10 caracteres de
   retrazo horizontal.
5. El generador de caracteres tiene dos bancos de 1 KB: banco 0 latino /
   ASCII y banco 1 cirílico KOI-7 N2. El banco se selecciona con el bit 3
   del puerto `6Eh` (8255 PC3), el mismo strap que selecciona la variante
   de 60/50 Hz y la tabla de teclado.
6. El glifo es de 8×8; el área activa de los caracteres alfanuméricos es
   de 5×7, con columnas y filas de separación. Los pseudográficos usan
   celdas más anchas/altas. Los descendentes y el subrayado usan la fila 7.
7. El carácter `24h` del banco latino no es `$` sino el signo monetario
   `¤`, que coincide con la leyenda `4 ¤` del teclado. Es una adaptación
   regional cubana.
8. El teclado envía códigos de 6 bits más los bits de Shift (D6) y Ctrl
   (D7). El BIOS traduce la tecla con la tabla latina (`07B6h`) o cirílica
   (`077Ah`) según el strap.
9. Shift+0 produce `0`, no `=`. Es un caso especial del firmware.
10. Caps Lock es el bit 2 del estado (`6Ch`), activo en bajo. No es una
    tecla de la matriz del 8279; es un interruptor separado.
11. El parser de ESC tiene un error de aritmética: las letras `M` a `U`
    no llegan a su rutina; sus funciones se alcanzan con las letras `V` a
    `Z`, con `[ \ ] ^ _` y, por un efecto colateral, con las minúsculas
    `a` a `d`. En concreto, `ESC b` ejecuta el reset suave y `ESC c` /
    `ESC d` activan y desactivan el parpadeo. Las funciones existen, pero
    no en las letras que la tabla original sugiere.
12. El modo local se activa con DLE (`10h`) y solo se sale con LF (`0Ah`).
    El `CPL` del firmware almacena `FFh`, no un simple 1, y no conmuta:
    una segunda DLE vuelve a activarlo.
13. El control de flujo de la UART usa XOFF con 44 caracteres en el buffer
    y XON cuando el contador llega a 10 y se había enviado XOFF; el buffer
    admite 51 caracteres. Como el bucle consume un byte por iteración, el
    contador pasa siempre por 10; no es una fragilidad real en operación
    normal.
14. El cursor es un bloque de hardware del 8275 (CC=00), no un glifo del
    generador de caracteres. La posición se envía con el comando `80h` y
    dos bytes (columna, fila).
15. El video IRQ rellena una fila sucia por interrupción usando la pila
    sobre la propia VRAM; las filas no sucias se saltan con el camino
    `POP HL` (el `CP A` fuerza Z=1 solo en el camino de fila sucia). El
    índice `VID_ROW_IDX` se reinicia en `IRQ_END` solo cuando hay una
    interrupción de teclado; los caminos de video y UART terminan en
    `IRQ_RET` y no lo reinician.
16. La ROM de programa ocupa `0000h-0737h`; las tablas de control, ESC,
    teclado y el relleno final ocupan `0738h-07FFh`.

### Muy probables

1. El 8255 está en `6Ch-6Fh` y es el interfaz de impresora/IRPR. La
   palabra de modo `95h` corresponde al grupo A en modo 0 (PA entrada,
   PC4-PC7 salida) y al grupo B en modo 1 (PB salida, PC0-PC2 handshake,
   PC3 entrada). Los valores `03h, 0Dh, 05h, 09h, 08h, 0Fh` son comandos
   BSR estándar (`D3-D1` = pin, `D0` = set/reset).
2. El puerto A del 8255 es la entrada de estado (IRQ de video, UART y
   teclado, straps de UART y Caps Lock, listo local). El puerto B es la
   salida de datos a la impresora. El puerto C contiene el handshake de
   impresora (PC0 `/OBF`, PC1 `/ACK`, PC2 `INTR`/`INTE B`), el strap de
   variante (PC3) y salidas PC4-PC7 de función física no confirmada.
3. Los dos LEDs del panel superior, **ALARM / ВНИМАНИЕ** y
   **ENLACE / СВЯЗЬ**, existen físicamente, pero **no está confirmado**
   qué señal los controla. El firmware no documenta una salida de LED;
   PC4, PC6 y PC7 se conmutan en el relleno de video, la inicialización y
   la campana, pero ninguna coincide de forma limpia con "alarma" o
   "enlace".
4. La impresora usa un handshake de "listo" en PC0 (`/OBF`): el BIOS
   espera a que `6Eh` bit 0 sea 1 antes de escribir el dato en `6Dh`.
5. El 8275 usa DMA para leer los códigos de carácter de la VRAM; el Z80
   actualiza la VRAM durante el retrazo o con la lógica de filas sucias.
   El emulador no modela el DMA ciclo a ciclo, sino el comportamiento
   observable.
6. El banco de fuente se selecciona con `6Eh` bit 3 (A10 del 2716_G); el
   LC3 del 8275 se usa para blanquear las líneas 8-11 de la celda, no para
   cambiar de banco.
7. La variante cirílica de 50 Hz y la latina de 60 Hz comparten el mismo
   hardware; el strap `6Eh` bit 3 selecciona fuente, tabla de teclado y
   número de líneas por fila. Es la adaptación de exportación a la URSS.

### Hipótesis / pendiente de verificar

1. La CPU exacta: Z80 original, U880 de la RDA o clon soviético
   (KR1858VM1 / T34VM1). El código es Z80, pero no se ha leído la
   serigrafía del integrado.
2. La capacidad y el tipo de los chips de RAM (2 KB en total; podrían ser
   2114, 6116 o equivalentes soviéticos).
3. La paleta de colores y el circuito de color. El BIOS no escribe
   atributos de color; el color puede ser global, por hardware externo, o
   no existir en esta revisión.
4. La asignación de las 18 posiciones de expansión del teclado (matriz
   4×4 más dos teclas), que en este ejemplar están **vacías y cubiertas
   por la carcasa**. Pertenecen a una variante de teclado más completa, con
   otro firmware o controlador; este BIOS de 2 KB solo define 64 códigos y
   no las soporta. No son teclas ocultas de este ejemplar.
5. La función de la leyenda **AP 2** de la tecla ESC. No aparece en el
   código de 2 KB; puede ser una tecla de modo de la variante completa o
   una función externa.
6. La función exacta de los LEDs ALARM/ENLACE y su polaridad.
7. El protocolo IRPR. El BIOS solo muestra salida a impresora; el IRPR
   pudo implementarse en otro firmware, en hardware externo o en una
   revisión posterior.

---

## 4. Índice de documentos

| Documento | Contenido |
|---|---|
| [`01_historia_y_contexto.md`](01_historia_y_contexto.md) | Linaje CID 702 / 7220 / 7205 / 7213, modelos posteriores 7221/7300/7305/7060, exportación, variante abaratada y fotos del teclado. |
| [`02_arquitectura_general.md`](02_arquitectura_general.md) | Diagrama de bloques, chips, memoria, video, teclado, interfaces y alimentación. |
| [`03_memoria_y_puertos.md`](03_memoria_y_puertos.md) | Mapa de memoria, variables, VRAM, puertos de E/S, 8255, 8275, 8279 y 8251. |
| [`04_video_y_caracteres.md`](04_video_y_caracteres.md) | 8275, temporización, 640×240/288, celda 8×10/12, glifo 8×8, bancos, KOI-7 N2, cursor, atributos y color. |
| [`05_teclado.md`](05_teclado.md) | Matriz, fotos, códigos, tabla latina/cirílica, modificadores, teclas especiales, zona de expansión vacía y evidencia del teclado completo. |
| [`06_comandos_y_protocolos.md`](06_comandos_y_protocolos.md) | Códigos de control, ESC intencionados vs efectivos, VT-52/VT-100, flujo XON/XOFF, impresora, IRPR/S2. |
| [`07_firmware_rutinas_y_errores.md`](07_firmware_rutinas_y_errores.md) | Arranque, rutinas, interrupciones, variables, errores y particularidades. |
| [`08_emulacion_y_verificacion.md`](08_emulacion_y_verificacion.md) | Cómo funciona el emulador, cómo arrancarlo, limitaciones y pruebas. |
| [`09_tablas_y_anexos.md`](09_tablas_y_anexos.md) | Tablas completas, checksums, referencias y glosario. |
| [`10_manual_usuario.md`](10_manual_usuario.md) | **Manual del usuario reconstruido** en estilo clásico de terminal: introducción, seguridad, instalación, controles, teclado, encendido, operación normal, comandos, impresora, mantenimiento, troubleshooting, especificaciones y apéndices. Nota: este manual es una reconstrucción técnica basada en ingeniería inversa y fotografías, no un facsímil del original. |
| [`11_puerto_com_adaptador.md`](11_puerto_com_adaptador.md) | Comunicaciones externas implementadas: COM y WebSocket en Python, WebSocket y Web Serial en la web, GUI integrada, Windows, límite de 9600, protocolo, pruebas y validación pendiente con hardware. |
| [`../webemu_cm7213/README.md`](../webemu_cm7213/README.md) | Emulador web autocontenido: uso, controles, pruebas, construcción y limitaciones. |
| [`../webemu_cm7213/ANALISIS_FACTIBILIDAD.md`](../webemu_cm7213/ANALISIS_FACTIBILIDAD.md) | Análisis detallado de la emulación web y plan de trabajo. |

---

## 5. Cómo usar esta documentación

* Para entender el hardware, empiece por `02_arquitectura_general.md` y
  `03_memoria_y_puertos.md`.
* Para reconstruir la pantalla, lea `04_video_y_caracteres.md`.
* Para el teclado y las fotos, lea `05_teclado.md`.
* Para programar o emular el protocolo, lea `06_comandos_y_protocolos.md`
  y `07_firmware_rutinas_y_errores.md`.
* Para ejecutar el emulador Python, lea `08_emulacion_y_verificacion.md`.
* Para abrir el emulador web, use `../webemu_cm7213/CIDmulatorCID7205_5.html`; la guía
  está en `../webemu_cm7213/README.md`.

Los documentos usan direcciones hexadecimales con el sufijo `h` y puertos
en hexadecimal. Las tablas de la ROM se citan por su dirección en el
listado `2716_95.lst`.

---

## 6. Advertencia sobre las fuentes históricas

Los datos del CID 702 y del CID 7220 provienen de `info.txt` y de las
patentes cubanas conservadas. Describen la línea de evolución, no
necesariamente el 7213 exacto. El 7213 fue una versión más barata: un solo
generador de caracteres de 2 KB con glifos de 8×8, cursor de bloque del
8275, 2 KB de RAM y un teclado reducido. Las capacidades de "VT-100 /
VT-240", los 7 colores y los "11 comandos directos + 46 especiales" deben
tomarse como parte del linaje o de versiones completas, no como una
descripción literal de este BIOS.

Las fotos del teclado muestran una variante cirílica reducida. La placa
conserva el espacio y las pistas para 18 teclas más (matriz 4×4 más dos
posiciones debajo), pero en este ejemplar **no hay switches ni keycaps** y
la carcasa cubre la zona. No se trata de teclas tapadas, sino de una
previsión de expansión sin poblar. Es una prueba material de la estrategia
de abaratamiento: la misma estructura podía venderse con un teclado
completo o con uno reducido, pero esta unidad es la reducida y el BIOS de
2 KB solo soporta los 64 códigos del bloque principal.

La variante completa no es una hipótesis de catálogo: las fotos de la
**CID 7221** y de la **CID 7300** muestran teclados con bloque
numérico/funciones. La información histórica sitúa en la 7221 el primer
teclado cubano con microcontrolador Intel 8748. Es **muy probable** que el
cambio de controlador llegara con esa generación y no con la 7205, pero
no está confirmado. Los modelos posteriores (7221, 7300, 7305 y 7060) se
documentan en `01_historia_y_contexto.md`, §5; sus capacidades no deben
atribuirse a este BIOS de 2 KB.

---

## 7. Estado y próximos pasos

* Documentación técnica: **completa y revisada** (documentos `01` a `11`, con las comunicaciones externas implementadas).
* **Manual del usuario reconstruido:** `docs/10_manual_usuario.md` en estilo clásico de terminal, con introducción, seguridad, instalación, teclado, comandos, impresora y especificaciones.
* Emulador headless: funcional, arranca el BIOS real y dibuja la pantalla.
* GUI Tkinter: probada, con capturas de ventana y de la pestaña Registros; la pestaña **Comunicaciones** integra COM y WebSocket (cliente/servidor) en la misma ventana.
* Emulador web: `webemu_cm7213/CIDmulatorCID7205_5.html`, un solo archivo autocontenido,
  con las dos ROM en base64, 68 teclas, eco local por defecto y panel de
  comunicaciones WebSocket/Web Serial. `_2` corrigió el teclado latino, `_3`
  el aspecto de Ctrl, Shift y Lock, `_4` la organización del panel lateral y
  `_5` añadió las comunicaciones; `_1`–`_4` quedan congeladas y las
  siguientes se numeran `_6`, etc.
* Suite de verificación: **49 OK, 0 fallos** en Python y en el navegador;
  **42 OK, 0 fallos** en comunicaciones web, **34 OK, 0 fallos** en el
  transporte Python y **6 OK, 0 fallos** en ComBridge. La validación con un
  adaptador USB-serie físico queda pendiente.
* Diagramas: PNG generados en `docs/fotos/`.
* Colorización: `docs/fotos/interior_colorizado.jpg`, generada por
  `colorizar_interior.py` a partir de la foto en blanco y negro y de la
  referencia en color.
* Paquete final: **96 archivos, 8,33 MiB**, con **49 OK, 0 fallos** y
  enlaces relativos correctos, en
  `C:\USER\download\Cuba_CM_7213.01\Cuba_CM_7213.01\`. Queda pendiente de
  regenerar tras la publicación de `_5` y la inclusión de las comunicaciones
  externas y su documentación.

Quedan como **pendientes de hardware**, no de documentación:

1. Medir la temporización real del 8275 y resolver la ambigüedad del HRTC.
2. Identificar la función física de PC4, PC6 y PC7 y el cableado de los
   LEDs `ALARM`/`ENLACE`.
3. Confirmar la CPU exacta (Z80, U880 o clon soviético) y los clones de
   los periféricos.
4. Verificar el protocolo IRPR en una unidad o en un firmware posterior.

Las correcciones que surjan de nuevas fotos, medidas o pruebas de hardware
se incorporarán a estos documentos y, si afectan al comportamiento, al
emulador.
