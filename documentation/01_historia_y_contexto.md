# 01 — Historia y contexto

## 1. La familia de videoterminales cubanas

La **CID-7205** no nació aislada. Forma parte de una línea de terminales
alfanuméricas diseñadas en Cuba por el ICID (Instituto Central de
Investigaciones Digitales) y fabricadas en el marco del **CAME**
(Consejo de Ayuda Mutua Económica), la organización de cooperación
económica de los países socialistas en las décadas de 1960, 1970 y 1980,
conocida en inglés como **COMECON**. En la nomenclatura cubana, el
programa de computadoras del CAME se organizó en dos líneas:

* **SUMCE** — Sistema Unificado de Máquinas Computadoras Electrónicas,
  nombre cubano del **ES EVM** (*Unified System of Electronic Computing
  Machines*). Se usaba como paraguas para todo el programa e incluía
  grandes máquinas (mainframes), minicomputadoras y demás equipos.
* **SUMMCE** — Sistema Unificado de **Mini-Máquinas** Computadoras
  Electrónicas, nombre cubano del **SM EVM** (*System of Small
  Computers*), dedicado a las minicomputadoras compatibles con PDP-11.
  Las dos `M` de SUMMCE vienen de "Mini-Máquinas".

La designación de exportación de esta terminal es **SM-7213** (en cirílico
`СМ-7213`; la etiqueta de la carcasa dice `CM 7213`), que pertenece al
**SUMMCE / SM EVM**. **CID-7205** es el nombre cubano; `SM-7213` es la
numeración de la línea de mini-máquinas.

Las tres primeras generaciones documentadas son:

| Modelo cubano | Designación de exportación (SUMMCE / SM EVM) | Año | CPU | Pantalla | Memoria | Fuente |
|---|---|---|---:|---|---|---|
| CID 702 | SM-7203 | 1978-1979 | 8080 / KR580IK80 (probable) | 20×72 | 1440 caracteres | 160 latinos/cirílicos + 64 gráficos, 5×7; 7 colores, parpadeo, inversión |
| CID 7220 | SM-1611 | 1981 | KR580IK80 (8080) | 80×24 | 2 KB | 100 latinos/cirílicos 5×7 + 64 gráficos 7×9; color opcional; dos regiones |
| CID 7205 | SM-7213 | 1981-1982 (desarrollo), 1984 (lanzamiento) | Z80 o clon: U880 / KR1858VM1 (código Z80 confirmado) | 80×24 | 2 KB | Un solo banco de 2 KB, glifos 8×8, 5×7 activos; variante latina/cirílica |

La información histórica de `info.txt` describe la CID 702 como el primer
terminal de video alfanumérico desarrollado y producido en masa en Cuba.
Tres prototipos se construyeron a partir de 1977; en octubre de 1979 (o
1978, según algunas fuentes) superó las pruebas internacionales conjuntas
y recibió la denominación SM-7203. Fue el primer producto tecnológico
cubano exportado y utilizó controladores Intel 8275 y 8279.

La CID 7220 / SM-1611 heredó y amplió esas capacidades. Se diseñó
maximizando la eficiencia en el uso de memoria y control, minimizando
componentes y dependencia de chips occidentales. Su diseño modular
permitía versiones simplificadas de bajo costo o completas, con módulos de
tabulación, transmisión de textos y color. Empleaba un KR580IK80 y un tubo
soviético 30LK10I; el frontal se fabricaba con fibra de vidrio y resina.
Su teclado incluía un teclado numérico que podía funcionar como teclado de
funciones en un modo alterno, generando secuencias de ESCAPE.

La **CID-7205** (designación SUMMCE / SM EVM **SM-7213**) es la generación
siguiente, más barata. Su desarrollo se sitúa alrededor de **1981-1982** y
su lanzamiento alrededor de **1984**. El análisis de las dos EPROM muestra
una reducción importante:

* Un solo 2716 de 2 KB para el generador de caracteres, con dos bancos de
  128 glifos de 8×8, en lugar de dos ROM de 1K×8 para 5×7 y 7×9.
* Un solo 2716 de 2 KB para el BIOS, con un repertorio de comandos
  reducido y un parser de ESC con errores.
* 2 KB de RAM total, de los cuales 1920 bytes son VRAM.
* Cursor de bloque del 8275, no un cursor de subrayado dibujado en la
  fuente.
* Teclado reducido, sin el teclado numérico/funciones de la 7220; la
  placa conserva las posiciones para 18 teclas adicionales, pero en la
  variante fotografiada **no están pobladas** y la carcasa las cubre.

---

## 2. La CID-7205 como versión de exportación (SM-7213)

El terminal fue exportado a la URSS y a otros países del campo socialista.
Eso explica dos características que se ven en la ROM y en las fotos:

> **La CPU física no está confirmada.** El firmware es código Z80 nativo,
> pero la serigrafía del integrado no se ha podido leer en las fotos. Además
> de un Z80 original, son plausibles los clones del CAME: el soviético
> **KR1858VM1 / T34VM1** y el **U880** fabricado en la República Democrática
> Alemana (VEB Mikroelektronik). El U880 es compatible a nivel de
> instrucciones y pines; su presencia sería coherente con el suministro
> multinacional del CAME. Ninguna de las tres opciones se da por confirmada.

1. **Doble variante latina/cirílica.** El bit 3 del puerto `6Eh` (8255
   PC3) selecciona:
   * `0`: fuente latina, tabla de teclado latina, 10 líneas por fila,
     60 Hz.
   * `1`: fuente cirílica KOI-7 N2, tabla de teclado cirílica, 12 líneas
     por fila, 50 Hz.

   El mismo strap cambia la altura de la celda y la frecuencia de cuadro.
   Es una adaptación de exportación: 50 Hz para la URSS y 60 Hz para
   Cuba/Latinoamérica.

2. **Teclado cirílico ЙЦУКЕН.** Las fotos muestran la variante cirílica
   con leyendas latinas JCUKEN (J C U K E N G...), no QWERTY. La tabla
   latina de la ROM es QWERTY; la tabla cirílica es la que corresponde a
   las leyendas cirílicas. En la variante cirílica, el usuario ve las
   letras cirílicas y sus equivalentes JCUKEN; en la variante latina, el
   teclado físico sería QWERTY y la tabla latina produciría QWERTY.

3. **Signo monetario `¤`.** El carácter `24h` del banco latino es `¤`, no
   `$`. La tecla `4` muestra `4 ¤`. Es una adaptación regional cubana, no
   un error de la ROM.

4. **Alfabeto cirílico reducido.** El teclado fotografiado tiene 32 letras
   cirílicas **impresas**: no tiene `Ё` ni `Ъ`. El extremo de la segunda
   fila, que en el teclado soviético estándar ocupa `Ъ`, aparece rotulado
   `:` / `*`. El firmware sí define `Ъ` en el código 55; por eliminación,
   su posición física es la tecla `—` de la cuarta fila, aunque el rótulo
   no lo indique. La asignación es **probable**, no confirmada. El
   firmware tiene una tabla cirílica de 60 bytes (códigos 0-59) que
   refleja la distribución observada.

---

## 3. Las fotos del teclado

Las tres fotos antiguas (`teclado1.jpg`, `teclado3.jpg`, `teclasdo2.jpg`)
muestran el mismo teclado desde ángulos ligeramente distintos. Las tres
fotos nuevas (`SM-7213.jpg`, `SM-7213_5.jpg`, `SM-7213_6.jpg`) completan
la información: la primera muestra la caja cerrada, la segunda la placa
sin caja y la tercera el conector del teclado. En el panel superior hay dos
LEDs rojos rotulados **ALARM / ВНИМАНИЕ** y **ENLACE / СВЯЗЬ**.


![Caja completa: tapa ciega sobre la expansión y LEDs bilingües](fotos/teclado_reducido_caja.jpg)

![Placa sin caja: 16 posiciones vacías en 4×4 y dos inferiores](fotos/teclado_reducido_pcb.jpg)

![Detalle del teclado](fotos/teclasdo2.jpg)

![Conector IDC azul del teclado](fotos/conector_teclado.jpg)

### 3.1 Distribución visible

La distribución es la estándar soviética ЙЦУКЕН, con leyendas latinas
JCUKEN. Las filas visibles son:

| Fila | Teclas de izquierda a derecha |
|---|---|
| 1 (superior) | `AP 2/ESC`, `; +`, `1 !`, `2 "`, `3 #`, `4 ¤`, `5 %`, `6 &`, `7 /`, `8 (`, `9 )`, `0`, `- =`, `ВЩ/BS`, `ПЧ/COPY` |
| 2 | `⇥ (TAB)`, `Й/J`, `Ц/C`, `У/U`, `К/K`, `Е/E`, `Н/N`, `Г/G`, `Ш/[`, `Щ/]`, `З/Z`, `Х/H`, `: *`, `↵`, `ЗБ/DEL` |
| 3 | `УС/CTRL`, `ЗМК/LOCK`, `Ф/F`, `Ы/Y`, `В/W`, `А/A`, `П/P`, `Р/R`, `О/O`, `Л/L`, `Д/D`, `Ж/V`, `Э/\`, `. >`, `⇤` |
| 4 | `СБТ/SCR`, `ВР/SHIFT`, `Я/Q`, `Ч/^`, `С/S`, `М/M`, `И/I`, `Т/T`, `Ь/X`, `Б/B`, `Ю/@`, `, <`, `/ ?`, `—`, `СБР/RESET` |
| 5 (inferior) | tres teclas sin rótulo (`PF1`-`PF3`), barra espaciadora, `↑`, `↓`, `←`, `→` |

Las cuatro filas principales tienen 15 teclas cada una y la inferior 8:
68 teclas visibles. Cuatro de ellas (`CTRL`, `LOCK`, `SHIFT`, `RESET`)
están fuera de la matriz del 8279, de modo que quedan 64 teclas
exploradas, una por código. La tecla `—` de la fila 4 es la posición
**probable** del código 55 (`Ъ`/`_`); la tecla `⇤` de la fila 3 es la
posición **hipotética** del código 57 (LF). La fila 2 no tiene una tecla
`Ъ` separada: termina en `: *`, `↵` y `ЗБ/DEL`.

Las leyendas latinas de las teclas cirílicas son la transliteración
JCUKEN, no la salida del modo latino. Ejemplos: `Й/J`, `Ц/C`, `У/U`,
`К/K`, `Е/E`, `Н/N`, `Г/G`, `Ш/[`, `Щ/]`, `З/Z`, `Х/H`, `Ф/F`, `Ы/Y`,
`В/W`, `А/A`, `П/P`, `Р/R`, `О/O`, `Л/L`, `Д/D`, `Ж/V`, `Э/\`, `Я/Q`,
`Ч/^`, `С/S`, `М/M`, `И/I`, `Т/T`, `Ь/X`, `Б/B`, `Ю/@`.

### 3.2 La variante reducida y la zona de expansión vacía

La placa del teclado conserva, a la derecha del bloque alfanumérico, las
posiciones para **18 teclas adicionales**: una matriz de 4×4 (16 teclas) y
dos posiciones más debajo. La foto de la placa sin caja demuestra que esas
posiciones están **vacías**: no hay switches, no hay keycaps y la carcasa
superior es una tapa ciega sobre esa zona. No son teclas ocultas ni
tapadas: es una **previsión de expansión no poblada** en esta unidad.

![Zona de expansión 4×4 sin switches ni keycaps](fotos/expansion_4x4.png)

Esto confirma que el ejemplar fotografiado es la **variante reducida** del
teclado, no una variante completa con una tapa. La estrategia de
abaratamiento es visible en tres niveles:

1. **Mecánica:** la placa y la carcasa son comunes con una variante
   superior; la reducida ahorra los 18 switches y sus keycaps.
2. **Electrónica:** el 8279 puede escanear hasta 8×8, pero el bloque
   visible ya ocupa los 64 códigos que define la tabla del BIOS. Las 18
   posiciones no tienen código asignado en esta ROM.
3. **Firmware:** la tabla de teclado tiene exactamente 64 entradas y el
   BIOS no contiene ninguna rutina que distinga una tecla de expansión.

Por tanto, las 18 posiciones pertenecen a una variante de teclado más
completa, probablemente con otro firmware, otro controlador o un modo
alterno. En la CID 7220 documentada el teclado numérico podía funcionar
como bloque de funciones generando secuencias de ESCAPE; es posible que la
variante completa del 7213 heredara esa idea, pero **no hay evidencia en
esta ROM de 2 KB**. Las hipótesis sobre su mapa (numérico 4×4, funciones
PF1-PF3, edición) quedan explícitamente sin confirmar.

La documentación del teclado (`05_teclado.md`) recoge la matriz visible y
las asignaciones confirmadas por la ROM; la zona de expansión se documenta
como **no poblada y no soportada por este BIOS**.

### 3.3 Los LEDs ALARM / ВНИМАНИЕ y ENLACE / СВЯЗЬ

En el panel superior, sobre la fila de teclas, hay dos LEDs rojos con
rótulos bilingües:

* **ALARM / ВНИМАНИЕ** (alarma).
* **ENLACE / СВЯЗЬ** (enlace).

El firmware del 7205 **no documenta** qué señal los gobierna. El 8255
tiene salidas libres (PC4, PC6 y PC7) y el BIOS las conmuta en momentos
concretos:

* PC7 se pone a 1 (`0Fh`) en la campana y en el error de RAM, y el
  temporizador lo alterna con `XOR 80h` sobre `6Eh`.
* PC6 se pone a 1 (`0Dh`) durante la inicialización.
* PC4 se pone a 1 (`09h`) durante el relleno de video y a 0 (`08h`) al
  terminar.

Ninguno de esos usos coincide de forma limpia con "alarma" o "enlace".
Los LEDs podrían estar cableados a otras señales (alimentación, estado de
la UART, un conector externo) o a lógica que el BIOS no controla. La
polaridad y el cableado exactos **no están confirmados**; las hipótesis
anteriores que asignaban PC2/PC6/PC7 a los LEDs se retiran.

![LEDs ALARM/ВНИМАНИЕ y ENLACE/СВЯЗЬ](fotos/leds_alarm_enlace.png)

En la foto de la caja ambos LEDs aparecen encendidos; eso solo indica que
el ejemplar estaba alimentado, no qué señal los gobierna.

### 3.4 La tecla AP 2 / ESC

La tecla superior izquierda tiene dos leyendas: **AP 2** y **ESC**. El
código de teclado 0 de la ROM produce ESC. La función AP 2 no aparece en
el BIOS de 2 KB. Puede ser:

* una tecla de modo de la variante completa (por ejemplo, "AP 2" =
  segundo puerto auxiliar o segunda página de aplicaciones);
* una función externa, cableada a lógica que el BIOS no controla;
* una leyenda heredada de otro modelo o de otra revisión de firmware.

Se documenta como **función no implementada en esta ROM**.

### 3.5 La tecla ПЧ / COPY

La tecla `ПЧ/COPY` (código 8) activa la solicitud de impresión de pantalla.
El BIOS la trata en `KBD_NORMAL`: si el código es 8, escribe
`PRINT_SCREEN_REQ` y el bucle principal ejecuta `PRINT_SCREEN`. La
leyenda `ПЧ` probablemente abrevia "печать" (imprimir).

### 3.6 La tecla СБТ / SCR

La tecla `СБТ/SCR` (código 3) es la tecla de scroll/página. El BIOS la
trata en `KEY3`: si hay un scroll pendiente (`SCROLL_PENDING`), sin Shift
hace scroll up; con Shift limpia la pantalla. Si no hay scroll pendiente,
no hace nada. La leyenda `SCR` confirma la función de scroll.

### 3.7 La tecla СБР / RESET

La tecla `СБР/RESET` (сброс = reset) es un reset de hardware, no una tecla
de la matriz del 8279. Reinicia la CPU y vuelve al vector `0000h`. No
genera un código de teclado.

### 3.8 Modificadores

* `УС/CTRL`: entrada de Control del 8279. El BIOS usa el bit D7 del
  código de tecla. Ctrl enmascara el carácter a sus 5 bits bajos
  (`AND 1Fh`), por lo que Ctrl+A = `01h`, Ctrl+1 = `11h` (XON), etc.
* `ЗМК/LOCK`: Caps Lock. Es un interruptor separado, leído en el bit 2
  del puerto de estado `6Ch` (activo en bajo). No es una tecla de la
  matriz.
* `ВР/SHIFT`: entrada de Shift del 8279. El BIOS usa el bit D6 del código
  de tecla. Shift invierte el bit 4 en dígitos/símbolos y el bit 5 en
  letras; la `0` es la excepción (no cambia).

### 3.9 Conector y recuento de teclas

El teclado se une a la placa principal mediante un cable plano con
conector IDC azul. La foto `SM-7213_6.jpg` muestra el conector y el cable
con la franja roja de pin 1; la foto `SM-7213_5.jpg` muestra el extremo
soldado en la placa del teclado. El número exacto de pines no se ha podido
contar con certeza (visualmente compatible con 2×17 o 2×20); queda como
dato pendiente de una medición directa.

![Conector IDC azul y cable plano del teclado](fotos/conector_teclado.jpg)

El bloque visible tiene **68 keycaps**: 64 posiciones de la matriz del
8279 más cuatro teclas fuera de la matriz (`CTRL`, `LOCK`, `SHIFT` y
`RESET`). La tabla de la ROM define 64 códigos, que coinciden una a una
con las posiciones exploradas. La zona de expansión de 18 posiciones no
está poblada ni soportada por este BIOS.

### 3.10 La variante de teclado completa sí existió

La unidad documentada es la variante reducida, pero la familia sí tuvo
teclados completos. La foto `img/CID 7300 [2].jpg` muestra a una operadora
usando una **CID 7300** con un teclado de bloque completo: fila de
funciones, bloque numérico y teclas de edición. Las fotos
`img/CID 7221 [1].jpg` y `img/CID 7221 [2].jpg` muestran la **CID 7221**
con un teclado igualmente completo, con bloque numérico/funciones
separado del bloque alfanumérico.

![CID 7300 con teclado completo](fotos/cid7300_teclado_completo.jpg)

![CID 7221 con teclado completo](fotos/cid7221_teclado_completo.jpg)

Esto demuestra que las 18 posiciones vacías de la placa del 7205 no eran
un caso aislado: la misma mecánica se ofrecía con dos niveles de
población. La 7205/7213 fotografiada es la versión económica; la
generación 7221/7300 generalizó el teclado completo y, según la
información histórica disponible, fue la primera en usar un
microcontrolador Intel 8748 en el teclado. No se sabe si el teclado
completo del 7205 conservaba el 8279 con otra ROM o si ya pasaba a un
controlador con más líneas de escaneo. La evidencia de la 7221 apunta a
que el cambio de controlador llegó con la generación siguiente.

---

## 4. Cronología y linaje

```
CID 702 / SM-7203 (1978-79)
  ├─ 8080 / KR580IK80 probable
  ├─ 8275 + 8279
  ├─ 20×72, 1440 caracteres
  ├─ 160 latinos/cirílicos 5×7 + 64 gráficos
  ├─ 7 colores, parpadeo, inversión
  └─ IRPR paralelo + S2 serie
        │
        ▼
CID 7220 / SM-1611 (1981)
  ├─ KR580IK80
  ├─ 80×24, 2 KB
  ├─ 100 latinos/cirílicos 5×7 + 64 gráficos 7×9
  ├─ color opcional, dos regiones de trabajo
  ├─ teclado numérico/funciones
  ├─ 11 comandos directos + 46 especiales
  └─ IRPR, S2, IRPS, video compuesto y TTL RGB
        │
        ▼
CID-7205 / SM-7213 (desarrollo 1981-1982, lanzamiento 1984)
  ├─ Z80 (código Z80 confirmado)
  ├─ 80×24, 2 KB
  ├─ un solo 2716 de fuente, 8×8, dos bancos
  ├─ 8275 + 8279 + 8251 + 8255
  ├─ variante latina 60 Hz / cirílica 50 Hz
  ├─ teclado reducido con 18 posiciones de expansión sin poblar
  └─ BIOS de 2 KB con repertorio VT-52-like
        │
        ▼
CID 7221 / CID 7300 (1986)
  ├─ 80×20, 160 latinos/cirílicos + 64 gráficos
  ├─ 7 colores, parpadeo, inverso
  ├─ teclado completo con Intel 8748
  ├─ pruebas de fábrica en CID 300/10
  └─ IPRS/S2 y VT-52/VT-100
        │
        ├──────────────► CID 7305
        │                 tarjeta gráfica Z80 para CID 1408
        │
        ▼
CID 7060 (1987)
  ├─ VT-240 / ReGIS / Tektronix 4010/4014
  ├─ 8086 + Z80 + NEC GDC 7220
  ├─ 800×240, 4 colores/grises
  └─ protector de pantalla a los 30 min
```

La 7213 es, por tanto, una **versión económica y de exportación** de la
familia. La reducción se ve en la fuente (un solo chip), en la RAM (2 KB),
en el cursor (bloque del 8275), en el teclado (sin el bloque numérico
completo en la variante fotografiada) y en el firmware (2 KB, con un
parser de ESC incompleto).

---

## 5. Modelos posteriores: 7221, 7300, 7305 y 7060

La línea no terminó en la 7205. Las fichas históricas de la familia y las
fotos del archivo permiten reconstruir cuatro modelos posteriores. Los
datos de esta sección son **muy probables** (provienen de la información
histórica recogida y de las fotos), pero no se han verificado contra el
hardware ni contra el firmware de cada modelo.

### 5.1 CID 7221 (1986)

* Pantalla de **80×20** caracteres.
* **160 caracteres** latinos/cirílicos y **64 caracteres gráficos**.
* Parpadeo, video inverso y **7 colores**.
* Componentes de la familia **CAME** (KR580).
* **Primer teclado cubano con microcontrolador Intel 8748.**
* Pruebas de fábrica con el **CID 300/10** mediante una interfaz especial.
* Pruebas de protocolo **IPRS/S2** y de compatibilidad **VT-52/VT-100**.

La 7221 es la primera heredera directa del 7205. Las fotos muestran un
teclado completo, con bloque numérico/funciones, y la información
histórica sitúa en este modelo el primer teclado cubano con el 8748. Eso
sugiere que la generación 7221 abandonó el esquema de matriz pasiva con
8279 de la 7205 por un teclado inteligente con su propio
microcontrolador. Es una inferencia **muy probable**, no un dato
confirmado por el firmware de la 7205.

### 5.2 CID 7300 (1986)

* Misma generación que la 7221.
* Teclado completo, como muestra la foto de la operadora.
* La etiqueta de la carcasa dice `CID 7300`.

No hay que confundir la 7300 con la 7305: la primera es un terminal
alfanumérico de la línea; la segunda es una tarjeta gráfica. La foto
`CID 7300 [2].jpg` es la evidencia más clara de que el teclado completo
no era una hipótesis de catálogo, sino un producto real.

### 5.3 CID 7305

* **Tarjeta gráfica basada en Z80** para la **CID 1408**.
* Añade **primitivas gráficas por secuencias de escape**.
* Biblioteca de soporte para **Pascal**.
* No es un terminal autónomo: se integra en la CID 1408.

La 7305 muestra la otra dirección de la familia: no solo terminales
alfanuméricos, sino módulos gráficos para las computadoras cubanas de la
época.

### 5.4 CID 7060 (1987)

* Terminal gráfico de alta gama.
* Compatibilidad **VT-240**, **ReGIS** y **Tektronix 4010/4014**.
* Arquitectura con **8086 + Z80 + controlador gráfico NEC GDC 7220**.
* Resolución de **800×240**, **4 colores o 4 grises**.
* **Protector de pantalla** que se activa a los **30 minutos**.

La 7060 es el techo de la línea y muestra hasta qué punto la familia se
diversificó: la 7205 era una terminal de caracteres de bajo costo; la
7060 era un terminal gráfico compatible con los estándares occidentales
más exigentes.

### 5.5 Lo que esto significa para la 7205

La 7205/7213 no es "el terminal cubano" en singular, sino el eslabón
económico de una familia que iba de la 702/7220 a la 7060. Su interés
está en que conserva la arquitectura Intel/CAME clásica (8275, 8279,
8251, 8255, Z80) en el formato más pequeño y barato posible. Las 18
posiciones vacías del teclado y el BIOS de 2 KB son decisiones de
abaratamiento, no limitaciones de la tecnología cubana de la época: la
misma industria fabricaba teclados completos con 8748 y terminales
gráficas con GDC 7220.

---

## 6. Las capacidades históricas y lo que realmente hace este BIOS

Los catálogos de la familia mencionan:

* emulación de VT-52, VT-100 y VT-240;
* modo gráfico;
* video compuesto y TTL RGB;
* puerto de impresora paralelo;
* 2 KB de buffer;
* 80×24;
* caracteres latinos y cirílicos de 5×7;
* 64 caracteres gráficos;
* parpadeo, video inverso y colores;
* dos regiones de trabajo;
* 11 comandos directos y 46 comandos especiales;
* protocolos IRPR, S2, IRPS;
* teclado numérico/funciones.

El BIOS de 2 KB analizado **no implementa todo eso**. Lo que se puede
confirmar es:

| Capacidad histórica | ¿En este BIOS? | Comentario |
|---|---|---|
| 80×24 | Sí | 24 filas de 80 columnas, VRAM de 1920 bytes |
| 2 KB de buffer | Sí | RAM total de 2 KB, 1920 bytes de VRAM |
| 5×7 en celda 8×8 | Sí | Glifo de 8×8, área activa 5×7, celda 8×10/12 |
| 64 gráficos | Sí | Códigos `00h-1Fh` pseudográficos, compartidos por ambos bancos |
| Latinos + cirílicos | Sí | Dos bancos de 128 glifos; KOI-7 N2 en el banco 1 |
| Parpadeo | Parcial | Cursor de bloque del 8275; el parpadeo de caracteres no se usa |
| Video inverso | Parcial | El cursor es a video inverso; no hay atributos por carácter |
| Colores | No en el BIOS | El 8275 puede atributos, pero el BIOS los enmascara; color externo/opcional |
| Dos regiones | No visible | No hay comandos de región en esta ROM; la página/scroll es lo más cercano |
| 11 directos + 46 especiales | No | El BIOS tiene 7 códigos de control + 26 letras ESC (con alias y errores) |
| VT-52 | Parcial | El repertorio y la identificación `ESC / K`/`ESC / L` son VT-52-like |
| VT-100 | No | No hay secuencias CSI/ANSI completas, ni modos de video, ni informes de estado |
| VT-240 | No | No hay rastro en 2 KB |
| Gráficos | Sí, pseudográficos | `ESC F` activa el mapa `5Fh-7Eh` → `00h-1Fh`; no es un modo de puntos |
| Impresora | Sí | Print screen, print line, auto print, aux on/off |
| IRPR | No visible | El 8255 es el candidato físico, pero el protocolo no está en el BIOS |
| S2 serie | Sí | 8251 a `5Ch/5Dh`, con XON/XOFF |
| IRPS | No visible | Podría ser hardware externo; no hay código |
| Teclado numérico | No en la variante fotografiada | 18 posiciones de expansión vacías y cubiertas; este BIOS no las soporta |

La discrepancia entre el catálogo y el BIOS es históricamente
significativa: el 7213 se diseñó para ser más barato, y el firmware de
2 KB es una prueba de ello. Las capacidades completas podrían estar en
otra revisión de ROM, en el modelo completo

---

## 7. Conclusión histórica

La SM-7213 es un ejemplo de **diseño modular y abaratamiento** en la
industria electrónica cubana de los años 80: conserva la arquitectura
básica de la familia (8275 + 8279 + 8251 + 8255, 80×24, 2 KB), pero
reduce la fuente a un solo chip, el cursor a un bloque de hardware, el
teclado a una variante sin el bloque numérico completo y el firmware a
2 KB con un repertorio limitado. La variante cirílica de 50 Hz y el signo
`¤` muestran la adaptación al mercado de exportación, especialmente a la
URSS. Las 18 posiciones de expansión vacías son la huella material de esa
estrategia: la misma placa y la misma carcasa podían venderse con un
teclado completo o con uno reducido, y esta unidad es la reducida.

La comparación con la 7221, la 7300, la 7305 y la 7060 sitúa a la 7205 en
su verdadero lugar: no fue el último ni el más capaz de los terminales
cubanos, sino el modelo de entrada de una línea que siguió creciendo en
teclado, color y gráficos. Esa perspectiva evita dos errores frecuentes:
presentar la 7205 como representante único de la familia y atribuirle
capacidades que pertenecen a modelos posteriores.
