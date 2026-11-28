# CIDmulatorCID7205

Es un emulador de la videoterminal cubana CID 7205, desarrollada por el Instituto Central de Investigación Digital entre 1981-82. 

<p align="center"><img width="1280" src="https://github.com/maikelsz/CIDmulatorCID7205/blob/main/CIDmulatorCID7205.png" /></p>

No es una simulación de comportamiento: ejecuta el BIOS original de 2 KB sobre un núcleo Z80 y emula los periféricos que el firmware usa.

No requiere instalación ni dependencias. Basta con abrir el archivo `CIDmulatorCID7205.html` en un navegador moderno (Chrome, Firefox, Edge, Safari).

O ir a este vínculo: <https://maikelsz.github.io/CIDmulatorCID7205/CIDmulatorCID7205web/CIDmulatorCID7205.html>

## 1. La familia de videoterminales cubanas

La **CID-7205** formó parte de una línea de terminales alfanuméricas diseñadas en Cuba por el ICID (Instituto Central de Investigaciones Digitales) y fabricadas en el marco del **CAME** (Consejo de Ayuda Mutua Económica), la organización de cooperación económica de los países socialistas en las décadas de 1960, 1970 y 1980, conocida en inglés como **COMECON**. En la nomenclatura cubana, el programa de computadoras del CAME se organizó en dos líneas:

* **SUMCE** — Sistema Unificado de Máquinas Computadoras Electrónicas, nombre cubano del **ES EVM** (*Unified System of Electronic Computing Machines*). Se usaba como paraguas para todo el programa e incluía grandes máquinas (mainframes), minicomputadoras y demás equipos.
* **SUMMCE** — Sistema Unificado de **Mini-Máquinas** Computadoras Electrónicas, nombre cubano del **SM EVM** (*System of Small Computers*), dedicado a las minicomputadoras compatibles con PDP-11. Las dos `M` de SUMMCE vienen de "Mini-Máquinas".

La designación de exportación de esta terminal es **SM-7213** (en cirílico `СМ-7213`; la etiqueta de la carcasa dice `CM 7213`), que pertenece al **SUMMCE / SM EVM**. **CID-7205** es el nombre cubano; `SM-7213` es la numeración de la línea de minicomputadoras.

Las tres primeras generaciones documentadas son:

| Modelo cubano | Designación de exportación (SUMMCE / SM EVM) | Año | CPU | Pantalla | Memoria | Fuente |
|---|---|---|---:|---|---|---|
| CID 702 | SM-7203 | 1978-1979 | 8080 / KR580IK80 | 20×72 | 1440 caracteres | 160 latinos/cirílicos + 64 gráficos, 5×7; 7 colores, parpadeo, inversión |
| CID 7220 | SM-1611 | 1981 | KR580IK80 (8080) | 80×24 | 2 KB | 100 latinos/cirílicos 5×7 + 64 gráficos 7×9; color opcional; dos regiones |
| CID 7205 | SM-7213 | 1981-1982 (desarrollo), 1984 (lanzamiento) | Z80 o clon: U880 / KR1858VM1 | 80×24 | 2 KB | Un solo banco de 2 KB, glifos 8×8, 5×7 activos; variante latina/cirílica |

La CID 702 fue el primer terminal de video alfanumérico desarrollado y producido en masa en Cuba. Tres prototipos se construyeron a partir de 1977; en octubre de 1979 (o 1978, según algunas fuentes) superó las pruebas internacionales conjuntas y recibió la denominación SM-7203. Fue el primer producto tecnológico cubano exportado y utilizó controladores Intel 8275 y 8279.

La CID 7220 / SM-1611 heredó y amplió esas capacidades. Se diseñó maximizando la eficiencia en el uso de memoria y control, minimizando componentes y dependencia de chips occidentales. Su diseño modular permitía versiones simplificadas de bajo costo o completas, con módulos de tabulación, transmisión de textos y color. Empleaba un KR580IK80 y un tubo soviético 30LK10I; el frontal se fabricaba con fibra de vidrio y resina. Su teclado incluía un teclado numérico que podía funcionar como teclado de funciones en un modo alterno, generando secuencias de ESCAPE.

La **CID-7205** / **SM-7213** es la generación siguiente. Su desarrollo se sitúa alrededor de **1981-1982** y su lanzamiento alrededor de **1984**. 

Aquí se emula la versión de exportación simplificada, más barata, de la videoterminal. Dispone de menos funciones, compatibilidad con otros estandares y conectividad que el modelo completo. 

| Modelo completa | Modelo simplificado | Comentario |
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

