# SM 7213.01 — Conjunto de software. Programa de prueba. Descripción de uso

**Traducción al español del manual original soviético**
«СМ 7213.01. Комплект ПО. Тестовая программа. Описание применения»
(documento `CID 7205.M1-00-02-01-00 31`, 1988).

| Dato | Valor |
|---|---|
| Archivo original | `manual/Manual_programa.pdf` (14 páginas, escaneo con texto OCR) |
| Documento | `CID 7205.M1-00-02-01-00 31` — encabezado de página: `CID 7205.M1 31` |
| Equipo | Videoterminal alfanumérico con modo gráfico **SM 7213.01** (CID 7205) |
| Año | 1988 |
| Idioma original | Ruso |
| Traducción | Español, página por página |
| Análisis de corrección | [`Manual_programa_ES_correccion.md`](Manual_programa_ES_correccion.md) |

> **Sobre esta traducción.** El texto se ha recuperado leyendo directamente los escaneos, no el OCR incrustado en el PDF (que contiene numerosos errores). Cada página del PDF se reproduce como imagen escaneada en `imagenes/Manual_programa/`. Se conservan los nombres de comandos, códigos y rótulos del original (por ejemplo `ESC Z`, `AP-2`, `ROLL UP`). Las páginas se numeran según el PDF (1–14); cuando el original lleva folio impreso, se indica también. Las lecturas dudosas y las correcciones al OCR se documentan en el archivo de análisis de corrección.

---

## Página 1 (PDF 1) — Portada

![Escaneo de la portada](imagenes/Manual_programa/pagina-01.png)

- **Encabezado:** СМ 7213.01
- **Ilustración:** videoterminal con monitor y teclado.
- **Título:** АЛФАВИТНО-ЦИФРОВОЙ ВИДЕОТЕРМИНАЛ С ГРАФИЧЕСКИМ РЕЖИМОМ СМ 7213.01
  *(Videoterminal alfanumérico con modo gráfico SM 7213.01)*
- **Serie:** ПРОГРАММНЫЕ ДОКУМЕНТЫ *(Documentos de programas)*
- **Marca inferior:** emco

---

## Página 2 (PDF 2) — Portada interior

![Escaneo de la portada interior](imagenes/Manual_programa/pagina-02.png)

> ПРЕДПРИЯТИЕ ПО ПРОИЗВОДСТВУ СРЕДСТВ ВЫЧИСЛИТЕЛЬНОЙ ТЕХНИКИ
>
> СИСТЕМА МАЛЫХ ЭЛЕКТРОННЫХ ВЫЧИСЛИТЕЛЬНЫХ МАШИН (СМ ЭВМ)
>
> АЛФАВИТНО-ЦИФРОВОЙ ВИДЕОТЕРМИНАЛ С ГРАФИЧЕСКИМ РЕЖИМОМ СМ 7213.01
>
> Комплект ПО
>
> ТЕСТОВАЯ ПРОГРАММА
>
> Описание применения
>
> CID 7205.M1-00-02-01-00 31
>
> 1988

**Traducción:**

> EMPRESA DE PRODUCCIÓN DE MEDIOS DE TÉCNICA COMPUTACIONAL
>
> SISTEMA DE PEQUEÑAS MÁQUINAS COMPUTADORAS ELECTRÓNICAS (SM EVM)
>
> VIDEOTERMINAL ALFANUMÉRICO CON MODO GRÁFICO SM 7213.01
>
> Conjunto de software
>
> PROGRAMA DE PRUEBA
>
> Descripción de uso
>
> CID 7205.M1-00-02-01-00 31
>
> 1988

---

## Página 3 (PDF 3) — Página impresa 2

![Escaneo de la página impresa 2](imagenes/Manual_programa/pagina-03.png)

*Encabezado:* `CID 7205.M1 31`

### 1. Propósito del programa

El objetivo del programa de prueba es comprobar el estado operativo del videoterminal alfanumérico SM 7213.01, teniendo en cuenta las respuestas de dicho videoterminal a los distintos comandos y secuencias (AP-2).

Una limitación del programa es que solo se comprueba un videoterminal en un momento dado.

### 2. Condiciones de empleo

Escrito en lenguaje ensamblador, el programa de prueba requiere trabajar en una computadora CID 300/10 (SM 2302) o cualquier equivalente con una capacidad de memoria de al menos 16 K palabras. Cuando el equipo se prueba con interfaz serie (C2 o IRPS), se necesita además otro videoterminal como consola de control.

El programa se ejecuta bajo el sistema operativo TMOS.

### 3. Descripción de las tareas

#### 3.1. Características del programa

El programa de prueba consta de 19 subrutinas que utilizan comandos y grupos funcionales de secuencias (AP-2). El paso de una subrutina a otra se realiza manualmente o de forma secuencial.

Las subrutinas que componen el programa de prueba, así como la información que aparece en la pantalla del videoterminal durante la ejecución de las subrutinas, tienen la siguiente descripción:

#### 3.1.1. Identificación del videoterminal (TERMINAL IDENTIFIER TEST) (Subrutina 1)

Esta subrutina transmite al videoterminal la secuencia de solicitud de identificación (`ESC Z`), a la que este debe responder con la secuencia `ESC/L` si hay un dispositivo de impresión conectado al videoterminal, o `ESC/K` si el dispositivo de impresión no está conectado. La identificación sirve para ajustar los parámetros de las subrutinas.

#### 3.1.2. Relleno de la pantalla con la letra E (FILL SCREEN WITH THE CHARACTER "E") (Subrutina 2)

La pantalla se rellena con la letra «E».

Esta subrutina comprueba la capacidad de memoria del bloque de imagen de la pantalla.

---

## Página 4 (PDF 4) — Página impresa 3

![Escaneo de la página impresa 3](imagenes/Manual_programa/pagina-04.png)

*Encabezado:* `CID 7205.M1 31`

**Formato de la información:**

```text
EEEEEEE......... E
EEEEEEE......... E
..................
..................
..................
EEEEEEE......... E
```

*(Esquema de la pantalla rellena de la letra «E».)*

#### 3.1.3. Peores condiciones para la RAM (DATA PATH TEST) (Subrutina 3)

Las filas impares se rellenan con los signos alternos «?» y «@». Las filas pares, con los signos «U» y «*». Cada uno de estos pares cambia por completo los bits de «0» a «1» y viceversa. Esta subrutina comprueba el funcionamiento de la memoria de refresco (RAM).

**Formato de la información:**

```text
@ ? @ ? @ ?
* U * U * U
@ ? @ ? @ ?
* U * U * U
@ ? @ ? @ ?
* U * U * U
```

#### 3.1.4. Filas completas (SINGLE CHAR.PER LINE) (Subrutina 4)

En la pantalla aparecen distintas filas, cada una de las cuales se rellena con un signo diferente.

Esta subrutina comprueba la posibilidad de representar todos los signos en la pantalla y, además, la ejecución del desplazamiento hacia arriba («ROLL UP»).

**Formato de la información:**

```text
AAAAAAAAAAAAAAA
BBBBBBBBBBBBBBB
CCCCCCCCCCCCCCC
DDDDDDDDDDDDDDD
```

#### 3.1.5. Signos desplazados (ROTATING PATTERN) (Subrutina 5)

Sustituye en cada fila el primer signo cuyo código lee, colocándolo en la siguiente posición de la fila. Se crea la impresión de un desplazamiento de los signos hacia la izquierda con cada «ROLL UP».

Esta subrutina comprueba la posibilidad de que aparezca en cada fila de la pantalla el conjunto completo de signos.

**Formato de la información:**

```text
!?# %&()*+,-./012...
?# %&()*+,-./0123...
# %&()*+,-./01234...
........................
```

---

## Página 5 (PDF 5) — Página impresa 4

![Escaneo de la página impresa 4](imagenes/Manual_programa/pagina-05.png)

*Encabezado:* `CID 7205.M1 31`

*(Continúa el formato de información de la subrutina 5, arriba.)*

#### 3.1.6. Desplazamiento del cursor (CURSOR MOTION TEST) (Subrutina 6)

Inicialmente esta subrutina coloca en la pantalla 5 números y después los sustituye por la letra «X». Esta operación se realiza al desplazar el cursor hacia abajo, hacia arriba, a la derecha y a la izquierda.

Esta subrutina comprueba el funcionamiento correcto del desplazamiento del cursor en las cuatro direcciones y de la secuencia AP-2 H («HOME»).

**Formato de la información:**

**Inicialmente:**

```text
+-------------------------------------+
+   5                                 +
+                                     +
+                                     +
+                                     +
+        2          1                 +
+                                     +
+                                     +
+        3          4                 +
+                                     +
---------------------------------------
```

**Después:**

```text
---------------------------------------
+                                     +
+   X                                 +
+                                     +
+                                     +
+                                     +
+        X          X                 +
+                                     +
+                                     +
+        X          X                 +
+                                     +
---------------------------------------
```

---

## Página 6 (PDF 6) — Página impresa 5

![Escaneo de la página impresa 5](imagenes/Manual_programa/pagina-06.png)

*Encabezado:* `CID 7205.M1 31`

#### 3.1.7. Tabulaciones fijas, retroceso de un paso y campana (Subrutina 7) (TAB., BACKSPACE, AND BELL TEST)

Al utilizar estos comandos se crea en la pantalla el siguiente formato:

```text
------------------------------
+        I              I
+        I              I
+        IA             IA
+        IAA            IAA
+        IAAA           IAAA
+        IAAAA          IAAAA
+        IAAAAA         IAAAAA
+        IAAAAAA        IAAAAAA
xxxxxxxxxxxxxxxxxxx
```

Al final se transmite el comando de campana.

#### 3.1.8. Borra la línea (ERASE LINE TEST) (Subrutina 8)

La pantalla se rellena con la letra «E» y se empiezan a borrar las líneas, desplazando el cursor 3 posiciones a la derecha respecto a la línea anterior. En la pantalla queda un triángulo de letras «E». Esta subrutina comprueba la función de borrado de línea desde la posición del cursor.

**Formato de la información:**

```text
--------------------
+      EEE
+      EEEEEE
+      EEEEEEEEE
+      EEEEEEEEEEEE
+
+
```

#### 3.1.9. Borra la pantalla (ERASE SCREEN TEST) (Subrutina 9)

La pantalla se rellena con la letra «E». Con la posición inicial del cursor en la posición 40 de la última línea, se utiliza el comando de borrado de pantalla y el cursor se desplaza hacia arriba. Al final de la operación solo quedan en la pantalla 40 signos en la primera línea.

#### 3.1.10. Ajuste de la visualización (VIDEO COUPLING TEST) (Subrutina 10)

Esta subrutina rellena la pantalla con líneas alternas con los signos «@» y «E», excepto en la primera y la última posición, donde se encuentra la letra T. Esto constituye una plantilla de control para comprobar la concordancia entre la señal de vídeo y los circuitos de sincronización.

---

## Página 7 (PDF 7) — Página impresa 6

![Escaneo de la página impresa 6](imagenes/Manual_programa/pagina-07.png)

*Encabezado:* `CID 7205.M1 31`

**Formato de la información:**

```text
T@@@@@@@@@T
TEEEEEEEEEET
T@@@@@@@@@T
TEEEEEEEEEET
```

*(Continúa la subrutina 10: filas alternas de «@» y «E» con «T» en los extremos.)*

#### 3.1.11. Direccionamiento del cursor (DIRECT CURSOR ADDRESSING TEST) (Subrutina 11)

Esta subrutina rellena la pantalla con un mismo texto en cada fila, pero no en forma secuencial. El orden de colocación de los signos lo determina un generador de números aleatorios.

El objetivo de la subrutina consiste en comprobar el direccionamiento directo del cursor.

#### 3.1.12. Recepción controlada (HOLD SCREEN MODE TEST) (Subrutina 12)

Esta subrutina hace posible el modo de recepción controlada del videoterminal, simula una pantalla llena y al final aparece el subtítulo:

> «ПРОВЕРЯЕТСЯ ВХОДНОЙ БУФЕР» (TESTING SILO REG)

que indica al operador que el videoterminal está a la espera de que se pulse la tecla «SCROLL». Tras pulsar dicha tecla se produce el desplazamiento de la información hacia arriba en una pantalla o en una línea, según la posición de la tecla «SHIFT» del teclado, y se reanuda la transmisión de información al videoterminal. La operación finaliza con la aparición en pantalla de la inscripción:

> «ПРОВЕРКА ВЫПОЛНЕНА» (SILO TEST DONE)

Esta subrutina comprueba el modo de recepción controlada, los comandos «XON» y «XOFF» y la capacidad del videoterminal de almacenar signos en el búfer de entrada.

#### 3.1.13. Conjunto especial con símbolos gráficos (GRAPHICS MODE AND REV. LINE FEED TEST) (Subrutina 13)

Primero se ordena al videoterminal que seleccione un conjunto especial de símbolos gráficos. Después aparece en la pantalla el conjunto de signos gráficos de que dispone el producto. Esta subrutina comprueba el conjunto de signos gráficos y «ROLL DOWN».

---

## Página 8 (PDF 8) — Página impresa 7

![Escaneo de la página impresa 7](imagenes/Manual_programa/pagina-08.png)

*Encabezado:* `CID 7205.M1 31`

#### 3.1.14. Impresión directa (PRINTER CONTROLLER MODE ENTERED) (Subrutina 14)

Una vez situado el videoterminal en este modo, se le transmite el texto utilizado en la subrutina 5, imprimiendo toda la información. En la pantalla no se observa ningún signo.

#### 3.1.15. Impresión del contenido de la pantalla (PRINT A SCREEN OFF E'S) (Subrutina 15)

El objetivo de esta subrutina consiste en imprimir la información contenida en la pantalla. Para ello la pantalla se rellena con el signo «E» y se transmite al dispositivo de impresión.

#### 3.1.16. Autoimpresión (AUTO PRINT MODE TEST) (Subrutina 16)

La línea se rellena con la letra «A» y se transmite el comando de nueva línea (LF). La línea se imprime. Esta operación se repite hasta rellenar la pantalla e imprimir 24 líneas.

#### 3.1.17. Eco del teclado (KEYBOARD ECHO LOOP) (Subrutina 17)

La función de esta subrutina incluye la devolución al videoterminal de los signos pulsados por el operador.

#### 3.1.18. Códigos del teclado (KEYBOARD ASCII AND OCTAL LOOP) (Subrutina 18)

En esta subrutina el signo recibido del teclado se transmite al videoterminal junto con su código.

#### 3.1.19. Modo gráfico (Subrutina 19)

La finalidad de este programa es el ensayo del modo gráfico. Con su ayuda se comprueba la entrada en el modo gráfico y la visualización del cursor en su posición inicial, con su posterior desplazamiento hasta el centro de la pantalla.

Se ensayan los comandos que permiten la visualización gráfica y su borrado, así como el trazado de vectores dibujando un cuadrado con sus diagonales.

Se comprueba la inversión de la señal de vídeo, la prohibición de visualización, la visualización y el apagado del cursor y de los puntos, realizando al mismo tiempo un símbolo con la marca (CID).

### 3.2. Carga y llamada

El programa, una vez cargado en la memoria interna de la computadora mediante el sistema TMOS, tiene varias direcciones de inicio de ejecución. Dichas direcciones y las funciones que se realizan a partir de ellas se recogen en la tabla 1.

---

## Página 9 (PDF 9) — Página impresa 8

![Escaneo de la página impresa 8](imagenes/Manual_programa/pagina-09.png)

*Encabezado:* `CID 7205.M1 31`

**Tabla 1.**

| Dirección | Función |
|---|---|
| 200 | Inicio normal de la ejecución del programa |
| 204 | Comenzar de nuevo la ejecución del programa |
| 210 | Ejecución de la subrutina 18 |
| 220 | Ejecución de la subrutina 17 |
| 224 | No se ejecutan las subrutinas que conciernen a las acciones del operador. |

#### 3.2.1

Si la dirección seleccionada es 000200, es necesario señalar que la posición que ocupa el bit 7 del registro de conmutadores tiene sus peculiaridades.

#### 3.2.2

Antes de establecer el bit 7 del registro de conmutadores en «0», la ejecución del programa de prueba se realizará para el videoterminal conectado a la computadora mediante la interfaz paralela (IRPR).

Por otro lado, si el bit 7 está en «1», el programa de prueba transmite al operador el siguiente mensaje:

> «ПЕРВЫЙ АДРЕС?» (FIRST LINE DEVICE ADDRESS?)

con el cual se ofrece al operador la posibilidad de elegir la variante para ejecutar el programa de prueba en el videoterminal conectado a la computadora mediante la interfaz paralela (IRPR) o la interfaz serie (C2 o IRPS), para lo cual es necesario pulsar la tecla indicando la dirección de la interfaz.

#### 3.2.3

Después de esto aparece en la pantalla el mensaje, cuyo texto cambia según haya o no error en el valor. Si hay error, el texto del mensaje será el siguiente:

> НАЧАЛЬНЫЙ АДРЕС НЕПРАВИЛЬНЫЙ (INVALID BUS ADDRESS TRY AGAIN)

e inmediatamente se repite el primer mensaje para que el operador introduzca el valor correcto. Si el valor es correcto, aparecerá en la pantalla el siguiente mensaje:

> ПОСЛЕДНИЙ АДРЕС? (LAST LINE DEVICE ADDRESS (CR IF NONE)

En esta situación el operador debe responder con la dirección, que dependerá de la cantidad de videoterminales que se prueban.

Si se prueba un solo videoterminal, basta con pulsar la tecla de retorno de cursor (CR).

---

## Página 10 (PDF 10) — Página impresa 9

![Escaneo de la página impresa 9](imagenes/Manual_programa/pagina-10.png)

*Encabezado:* `CID 7205.M1 31`

### 4. Datos de entrada y salida

#### 4.1. Datos de entrada

##### 4.1.1

Antes de comenzar a trabajar con el programa de prueba, el usuario debe informar sobre la presencia de un dispositivo de impresión conectado al videoterminal, sobre la necesidad de esperar entre la ejecución de cada prueba, etc. Dicha información se proporciona mediante los registros de conmutadores de la computadora.

##### 4.1.2

A continuación se indican los bits del registro de conmutadores y la información asociada a cada uno de ellos.

| Bits | Información |
|---|---|
| Bit 15 = 1 | Se detiene la ejecución del programa al detectarse un error. |
| Bit 14 = 1 | Terminada la ejecución de una de las subrutinas, en lugar de pasar a la siguiente, se inicia de nuevo la ejecución de la subrutina recién ejecutada. |
| Bit 13 = 1 | Prohíbe la transmisión del mensaje sobre la presencia de error. |
| Bit 12 = 1 | Prohíbe la demora del inicio de la ejecución de la subrutina tras finalizar la ejecución de la subrutina anterior. |
| Bit 11 = 1 | Indica que las subrutinas 14, 15 y 16 no se ejecutan. |
| Bit 08 = 1 | La subrutina indicada en los bits 0 a 4 entra en bucle. |
| Bit 07 = 1 | Permite el cambio de la secuencia de ejecución de la subrutina mediante el teclado. |
| Bit 02 = 1 | Activa el bit de paridad. |
| В00–01=00 | Controla paridad par. |
| В00–01=01 | Controla paridad impar. |
| В00–01=10 | Bit de paridad siempre a 0. |
| В00–01=11 | Bit de paridad siempre a 1. |

---

## Página 11 (PDF 11) — Página impresa 10

![Escaneo de la página impresa 10](imagenes/Manual_programa/pagina-11.png)

*Encabezado:* `CID 7205.M1 31`

#### 4.1.3. Control desde el teclado

Cuando el Bit 7 = 1, el programa puede controlarse desde el teclado. Para ello se utilizan dos símbolos:

– Cuando se pulsa la tecla «/», el programa que se ejecuta en ese momento se interrumpe y aparece en la pantalla el mensaje:

> «НАЧНИТЕ ВЫПОЛНЕНИЕ ПРОГРАММЫ ОТ ПРОВЕРКИ, КОТОРОЙ СООТВЕТСТВУЕТ БУКВА (A–Q)».
> (START AT TEST PATTERN LETTER A THRU Q).

De este modo se pregunta al operador desde qué subrutina desea comenzar la comprobación. El operador debe pulsar una tecla de «A» a «Q», ya que cada una de ellas corresponde a una de las subrutinas.

– Por otra parte, si se pulsa la tecla «\», la ejecución de la subrutina se interrumpe y en este caso aparecerá en la pantalla el mensaje:

> «ПОПАДАЕТ В ЦИКЛ ПРОВЕРКИ, КОТОРОЙ СООТВЕТСТВУЕТ БУКВА (A–Q).
> (LOOP ON TEST PATTERN LETTER (A THRU Q))

La letra, comprendida entre A y Q, pulsada por el usuario en respuesta a este mensaje, corresponde a una de las subrutinas, la cual entra en el ciclo de ejecución. Esto significa que, tras finalizar la subrutina indicada, comienza de nuevo su ejecución.

En la tabla 2 se muestra la letra correspondiente a cada una de las subrutinas.

**Tabla 2**

| Subrutina | Letra correspondiente |
|---:|:---:|
| 1 | A |
| 2 | B |
| 3 | C |
| 4 | D |
| 5 | E |
| 6 | F |
| 7 | G |
| 8 | H |
| 9 | I |
| 10 | J |
| 11 | K |
| 12 | L |
| 13 | M |
| 14 | N |
| 15 | O |
| 16 | P |
| 17 | Q |

*(La tabla 2 del original solo enumera las subrutinas 1–17; las subrutinas 18 y 19 no figuran en ella.)*

---

## Página 12 (PDF 12) — Página impresa 11

![Escaneo de la página impresa 11](imagenes/Manual_programa/pagina-12.png)

*Encabezado:* `CID 7205.M1 31`

### 4.2. Datos de salida

El programa de prueba, en caso de detectar un error durante su ejecución o de ser necesario establecer la interacción con el operador, transmite al videoterminal distintos tipos de mensajes, como por ejemplo:

#### a) El videoterminal no transmite

**Formato:**

```text
ERR PC      VT NUM      TST NUM
 XXX         qqq         YYY
```

donde:
- `XXX` — dirección en la que se produjo el error
- `qqq` — dirección del registro de salida del videoterminal
- `YYY` — número de la comprobación en la que se produjo el error

#### b) Código de identificación incorrecto

**Formato:**

```text
ERR PC      VT NUM      1ST WD      2HD WD      3RD WD
 XXX         qqq         YYY         ZZZ         PPP
```

donde:
- `XXX` — dirección donde se produjo el error
- `qqq` — dirección de los registros de estado
- `YYY` — primer carácter recibido
- `ZZZ` — segundo carácter recibido
- `PPP` — tercer carácter recibido

*(En el original el encabezado de la cuarta columna está impreso «2HD WD», probable errata por «2ND WD», 2.º carácter.)*

#### c) El signo de entrada es incorrecto

**Formato:**

```text
ERR PC      VT NUM      TST NUM     EX?CT       RECV
 XXXXXX      qqqqqq      YYYYYY      ZZZZZZ      PPPPPP
```

donde:
- `XXXXXX` — dirección donde se detectó el error
- `qqqqqq` — dirección de estado de los registros del videoterminal
- `YYYYYY` — número de la subrutina donde se detectó el error
- `ZZZZZZ` — señal esperada
- `PPPPPP` — señal recibida

#### d) Dirección inicial incorrecta

Error al pulsar la dirección de la interfaz del videoterminal en prueba.

---

## Página 13 (PDF 13) — Página impresa 12

![Escaneo de la página impresa 12](imagenes/Manual_programa/pagina-13.png)

*Encabezado:* `CID 7205.M1 31`

#### e) Información de fin de comprobación

**Formato:**

```text
PASS #      XXX      # OF ERRORS      YYY
```

donde:
- `XXX` — cantidad de comprobaciones ejecutadas del programa de prueba
- `YYY` — cantidad de errores detectados

---

## Página 14 (PDF 14) — Página impresa 13

![Escaneo de la página impresa 13](imagenes/Manual_programa/pagina-14.png)

*Encabezado:* `CID 7205.M1 31`

### Hoja de registro de modificaciones

*(Formulario en blanco; no contiene anotaciones.)*

---

## Erratas y observaciones

*Notas del traductor ajenas al texto original.*

- **L395 (PDF 9) — errata del original corregida en la traducción:** el original imprime `INVALID BUSS ADDRESS`; se corrige a `INVALID BUS ADDRESS` (`BUS`, no `BUSS`).
- **Erratas y rarezas del original conservadas:** `1ST WD / 2HD WD / 3RD WD` (L523; errata por `2ND`); `EX?CT` (L541; encabezado degradado, probable `EXPECT`/`EXECT`); `(CR IF NONE` sin paréntesis de cierre (L399); `В00–01=…` con `В` cirílica (L435–L438); tablas 1 y 2 reconstruidas por legibilidad.
- **Encabezados fieles al original:** §3.1.7 (L235) lleva el título inglés detrás del paréntesis de subrutina; §3.1.19 (L347) no lleva título inglés; §3.1.8 (L254) y §3.1.9 (L270) son enunciados verbales. Los paréntesis de subrutina se unificaron a `(Subrutina N)`.
