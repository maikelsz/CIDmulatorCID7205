# SM 7213.01 — Videoterminal alfanumérico con modo gráfico. Manual de uso

**Traducción al español del manual original soviético**
«СМ 7213.01. Руководство по эксплуатации»
(documento `CID 7205.M1-00-00-00-00 РЭ`, 1988).

| Dato | Valor |
|---|---|
| Archivo original | `manual/Manual_usuario.pdf` (106 páginas, escaneo de imagen sin capa de texto) |
| Documento | `CID 7205.M1-00-00-00-00 РЭ` — encabezado de página: `CID 7205.M1 РЭ` |
| Equipo | Videoterminal alfanumérico con modo gráfico **SM 7213.01** (CID 7205) |
| Año | 1988 |
| Idioma original | Ruso |
| Traducción | Español, página por página (completa: 106 páginas) |
| Análisis de corrección | [`Manual_usuario_ES_correccion.md`](Manual_usuario_ES_correccion.md) |

> **Sobre esta traducción.** El PDF original no tiene capa de texto OCR: cada página es una imagen escaneada. El texto se recupera leyendo directamente los escaneos. Cada página del PDF se reproduce como imagen en `imagenes/Manual_usuario/`. Se conservan los nombres de comandos, códigos y rótulos del original. Las lecturas dudosas y las decisiones de transcripción se documentan en el archivo de análisis de corrección. Las páginas se numeran según el PDF (1–106); cuando el original lleva folio impreso, se indica también.

> **Convención de términos.** En el texto se da el término en español seguido, entre paréntesis, del original ruso (p. ej., «bloque central (ЦБ)», «generador de caracteres (ГЕНЕРАТОР ЗНАКОВ)»), para facilitar su localización en el escaneo. Se conservan las siglas y rótulos originales de teclas, señales y circuitos.

### Glosario de siglas (ES ↔ RU)

| Español | Ruso | Significado |
|---|---|---|
| bloque central | ЦБ | Центральный блок |
| bloque de restauración y sincronización | БВС | Блок восстановления и синхронизации |
| generador de caracteres y visualización | ГЗО | Генератор знаков и отображения |
| bloque gráfico | ГБ | Графический блок |
| bloque lógico | ЛБ | Логический блок |
| bloque de entrada/salida | В/В | Блок ввода/вывода |
| teclado | Кл | Клавиатура |
| monitor de TV | МТВ | Монитор ТВ |
| fuente de alimentación | ИП | Источник питания |
| dispositivo de impresión | ПУ | Печатающее устройство |
| memoria programable (PROM) | ППЗУ | Программируемое постоянное запоминающее устройство |
| memoria de acceso aleatorio (RAM) | ОЗУ | Оперативное запоминающее устройство |
| juego de repuestos y herramientas (ZIP) | ЗИП | Комплект запасных частей, инструмента и принадлежностей |
| computadora | ЭВМ | Электронная вычислительная машина |
| interfaz serie (bucle de corriente) | ИРПС | Интерфейс радиальный последовательный |
| interfaz paralela | ИРПР | Интерфейс радиальный параллельный |
| manual de uso | РЭ | Руководство по эксплуатации |
| НОТО (se conserva) | НОТО | Sigla original; no se desarrolla en el texto |
| ТУП (se conserva) | ТУП | Sigla original; no se desarrolla en el texto |

---

## Página 1 (PDF 1) — Portada

![Escaneo de la portada](imagenes/Manual_usuario/pagina-001.png)

- **Encabezado:** СМ 7213.01
- **Ilustración:** videoterminal con monitor y teclado.
- **Título:** АЛФАВИТНО-ЦИФРОВОЙ ВИДЕОТЕРМИНАЛ С ГРАФИЧЕСКИМ РЕЖИМОМ СМ 7213.01
  *(Videoterminal alfanumérico con modo gráfico SM 7213.01)*
- **Subtítulo:** РУКОВОДСТВО ПО ЭКСПЛУАТАЦИИ *(Manual de uso)*
- **Marca inferior:** emco

---

## Página 2 (PDF 2) — Portada interior

![Escaneo de la portada interior](imagenes/Manual_usuario/pagina-002.png)

> ПРЕДПРИЯТИЕ ПО ПРОИЗВОДСТВУ СРЕДСТВ ВЫЧИСЛИТЕЛЬНОЙ ТЕХНИКИ
>
> СИСТЕМА МАЛЫХ ЭЛЕКТРОННЫХ ВЫЧИСЛИТЕЛЬНЫХ МАШИН (СМ ЭВМ)
>
> АЛФАВИТНО-ЦИФРОВОЙ ВИДЕОТЕРМИНАЛ С ГРАФИЧЕСКИМ РЕЖИМОМ СМ 7213.01
>
> Руководство по эксплуатации
>
> CID 7205.M1-00-00-00-00 РЭ
>
> 1988

**Traducción:**

> EMPRESA DE PRODUCCIÓN DE MEDIOS DE TÉCNICA COMPUTACIONAL
>
> SISTEMA DE PEQUEÑAS MÁQUINAS COMPUTADORAS ELECTRÓNICAS (SM EVM)
>
> VIDEOTERMINAL ALFANUMÉRICO CON MODO GRÁFICO SM 7213.01
>
> Manual de uso
>
> CID 7205.M1-00-00-00-00 РЭ
>
> 1988

---

## Página 3 (PDF 3) — Página impresa 2: Contenido

![Escaneo de la página impresa 2 (contenido)](imagenes/Manual_usuario/pagina-003.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 2

### СОДЕРЖАНИЕ (Contenido) — СТР. (Pág.)

| Sección | Título (ruso) | Traducción | Pág. |
|---:|---|---|---:|
| 1. | Назначение | Finalidad | 4 |
| 2. | Технические данные | Datos técnicos | 4 |
| 2.1 | Основные характеристики | Características principales | 4 |
| 2.2 | Команды алфавитно-цифрового режима | Comandos del modo alfanumérico | 6 |
| 2.3 | Команды графического режима | Comandos del modo gráfico | 11 |
| 2.4 | Другие характеристики | Otras características | 13 |
| 3. | Комплект поставки | Conjunto de suministro | 14 |
| 4. | Устройство и работа видеотерминала | Construcción y funcionamiento del videoterminal | 14 |
| 4.1 | Режимы работ | Modos de funcionamiento | 15 |
| 4.2 | Формы работ с видеотерминалом | Formas de trabajo con el videoterminal | 15 |
| 4.3 | Методы передачи | Métodos de transmisión | 16 |
| 4.4 | Описания сигналов передачи | Descripción de las señales de transmisión | 17 |
| 4.5 | Описание сигналов печати | Descripción de las señales de impresión | 20 |
| 4.6 | Описание видеотерминала | Descripción del videoterminal | 20 |
| 5. | Указания по мерам безопасности | Instrucciones sobre medidas de seguridad | 41 |
| 6. | Подготовка к работе | Preparación para el trabajo | 41 |
| 7. | Порядок работы | Procedimiento de trabajo | 42 |
| 7.1 | Клавиатура | Teclado | 42 |
| 7.2 | Работа в режиме ЭВМ | Trabajo en modo computadora | 50 |
| 7.3 | Работа в режиме печати | Trabajo en modo impresión | 50 |
| 8. | Монтаж видеотерминала | Montaje del videoterminal | 50 |
| 9. | Пуск видеотерминала | Arranque del videoterminal | 52 |
| 10. | Сдача в эксплуатацию смонтированного видеотерминала | Puesta en servicio del videoterminal montado | 54 |
| 11. | Условия хранения и транспортировки | Condiciones de almacenamiento y transporte | 55 |
| 11.1 | Хранение | Almacenamiento | 55 |
| 11.2 | Транспортировка | Transporte | 55 |
| 12. | Техническое обслуживание | Mantenimiento técnico | 55 |
| 13. | Маркировка и упаковка | Marcado y embalaje | 58 |
| 14. | Сведения о хранении | Datos sobre el almacenamiento | 59 |
| 15. | Учет работы видеотерминала | Registro del funcionamiento del videoterminal | 60 |

---

## Página 4 (PDF 4) — Página impresa 3: Contenido (continuación)

![Escaneo de la página impresa 3 (contenido, continuación)](imagenes/Manual_usuario/pagina-004.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 3

### СОДЕРЖАНИЕ (продолжение) — Contenido (continuación) — СТР. (Pág.)

| Sección | Título (ruso) | Traducción | Pág. |
|---:|---|---|---:|
| 16. | Сведения о ремонте видеотерминала | Datos sobre la reparación del videoterminal | 62 |
| 17. | Учет технического обслуживания | Registro del mantenimiento técnico | 64 |
| 18. | Свидетельство о приемке | Certificado de recepción | 65 |
| 19. | Гарантийное обязательство | Garantía | 66 |

### ПРИЛОЖЕНИЯ — Apéndices — СТР. (Pág.)

| N.º | Título (ruso) | Traducción | Pág. |
|---:|---|---|---:|
| 1. | Таблица кода КОИ-7 Набор 0 (КОИ-7 Н0) | Tabla del código KOI-7, juego 0 (KOI-7 N0) | 67 |
| 2. | Таблица кода КОИ-7 Набор 1 (КОИ-7 Н1) | Tabla del código KOI-7, juego 1 (KOI-7 N1) | 68 |
| 3. | Таблица кода КОИ-7 Набор 2 (КОИ-7 Н2) | Tabla del código KOI-7, juego 2 (KOI-7 N2) | 69 |
| 4. | Краткое описание последовательностей АР-2 (ESC) | Breve descripción de las secuencias AP-2 (ESC) | 70 |
| 5. | Соответствие между знаками и координатами для "АР-2 У" | Correspondencia entre caracteres y coordenadas para «AP-2 U» | 71 |
| 6. | Расположение клавиш латинского алфавита ("QWERTY") | Disposición de las teclas del alfabeto latino ("QWERTY") | 73 |
| 7. | Расположение клавиш латинского алфавита и кириллицы (ГОСТ 14289-69) | Disposición de las teclas del alfabeto latino y cirílico (GOST 14289-69) | 74 |
| 8. | Сигналы последовательного интерфейса С2 и ИРПС с ЭВМ | Señales de la interfaz serie C2 e IRPS con la computadora | 75 |
| 9. | Сигналы параллельного интерфейса ИРПР с ЭВМ | Señales de la interfaz paralela IRPR con la computadora | 77 |
| 10. | Сигналы интерфейса с печатающим устройством | Señales de la interfaz con el dispositivo de impresión | 79 |
| 11. | Таблица специального набора с графическими символами | Tabla del juego especial con símbolos gráficos | 80 |
| 12. | Точечные матрицы генератора знаков | Matrices de puntos del generador de caracteres | 81 |
| 13. | Информация о переключателе и перемычках логического блока СМ 7213.01 | Información sobre el conmutador y los puentes del bloque lógico SM 7213.01 | 85 |
| 14. | Краткое описание прямых команд видеотерминала | Breve descripción de los comandos directos del videoterminal | 87 |
| 15. | Описание команд графического режима | Descripción de los comandos del modo gráfico | 88 |
| 16. | Таблица команд прямого позиционирования графического курсора | Tabla de comandos de posicionamiento directo del cursor gráfico | 89 |
| 17. | Комплект ЗИП | Juego de repuestos y herramientas (ZIP) | 90 |
| 18. | Свидетельство об упаковке видеотерминала | Certificado de embalaje del videoterminal | 91 |
| 19. | Элементы взаимосвязи и настройки видеотерминала | Elementos de interconexión y ajuste del videoterminal | 92 |
| 20. | Приемо-сдаточные испытания | Pruebas de recepción y entrega | 93 |
| 21. | Таблица соединений разъемов замкнутой петли (ИРПС, С2 и ИРПР) | Tabla de conexiones de los conectores del bucle cerrado (IRPS, C2 e IRPR) | 99 |
| 22. | Шаблоны для измерения искажений на экране | Plantillas para medir distorsiones en la pantalla | 100 |
| 23. | Методика технического обслуживания | Metodología del mantenimiento técnico | 102 |
| 24. | Алфавитно-цифровой видеотерминал. Электрическая схема подключения | Videoterminal alfanumérico. Esquema eléctrico de conexión | 103 |
| 25. | Логический блок. Электрическая схема подключения | Bloque lógico. Esquema eléctrico de conexión | 104 |

---

## Página 5 (PDF 5) — Página impresa 4

![Escaneo de la página impresa 4](imagenes/Manual_usuario/pagina-005.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 4

### 1. Назначение (Finalidad)

El videoterminal alfanumérico con modo gráfico SM 7213.01 está destinado a la comunicación «hombre-máquina» con entrada a través del teclado y visualización en la pantalla de información alfanumérica, símbolos gráficos e información gráfica que proceden de la computadora o se introducen mediante el teclado, siempre en modo computadora (línea), como terminal remoto o consola de control en cualquier sistema computacional.

Este videoterminal se emplea en aquellos lugares donde se requiere una comunicación rápida y fiable con cualquier sistema computacional. Tiene una aplicación especial como consola de control: en sistemas de reservas, en procesos tecnológicos, en centros de enseñanza, en sanidad, etc.

### 2. Технические данные (Datos técnicos)

#### 2.1. Основные характеристики (Características principales)

1) tamaño de la pantalla (en diagonal): 400 mm;
2) dimensiones de la pantalla útil: (265 +/− 10) × (195 +/− 10) mm;
3) número de líneas: 24 en modo alfanumérico;
4) número de caracteres por línea: 80 en modo alfanumérico;
5) número de caracteres en pantalla: 1920 en modo alfanumérico;
6) formato de la imagen gráfica:
   - horizontal: 512 puntos;
   - vertical: 256 puntos;
7) tipo de deflexión del haz: magnética;
8) método de deflexión del haz: raster;
9) método de generación de caracteres: matriz de puntos 7×8;
10) no linealidad de la imagen: 10 %;
11) distorsión geométrica: 2 %;
12) brillo de la pantalla: 100 cd/m²;
13) generador de caracteres: memoria programable (ППЗУ) (véase apéndice 12);
14) juego de caracteres a elegir:
   - Letras mayúsculas del alfabeto latino y del cirílico. Tabla de códigos KOI-7 N2, ST SEV 356-76, MV y SPD. Código de siete bits (véase apéndice 3);
   - Letras mayúsculas y minúsculas del alfabeto latino. Tabla de códigos KOI-7 N0, ST SEV 356-76, MV y SPD. Código de siete bits (véase apéndice 1);
   - Letras mayúsculas y minúsculas del alfabeto cirílico. Tabla de códigos KOI-7 N1, ST SEV 356-76, MV y SPD. Código de siete bits (véase apéndice 2);

---

## Página 6 (PDF 6) — Página impresa 5

![Escaneo de la página impresa 5](imagenes/Manual_usuario/pagina-006.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 5

- Juego especial con símbolos gráficos (véase apéndice 11). La entrada y la salida de este juego se realizan mediante secuencias AP-2.

**Nota.** La selección del juego de caracteres conforme a ST SEV 356-76 se realiza mediante el puente ХА10 del bloque lógico CID 7205.M1 (véase apéndice 13);

15) formato del cursor alfanumérico: bloque intermitente;
16) formato del cursor gráfico: cruz intermitente;
17) posibilidad de superposición simultánea de información alfanumérica y gráfica en la pantalla;
18) desplazamiento del cursor:
    - por comando;
    - por direccionamiento directo;
19) teclado: alfanumérico (véanse apéndices 6 y 7);
20) interfaz con la computadora:
    - serie o paralela según la variante del bloque lógico (CID 7205.M1-01-00-01-00, serie; CID 7205.M1-01-00-01-00/01, paralela);

    **serie:** C2 conforme a la recomendación V24 del CCITT y con un conjunto de circuitos que garantizan el funcionamiento en modo dúplex por líneas de comunicación no conmutadas;

    **IRPS** (NM MPK según VT 10-78). Interfaz para la conexión radial de dispositivos con transmisión serie de información IRPS;

    **paralela:** IRPR (MM SM EVM 013-77). Videoterminal alfanumérico. Requisitos para la salida IRPR y con NM MPK según VT 29-80;

21) velocidades de comunicación seleccionables para la interfaz serie: 75, 150, 200, 300, 600, 1200, 2400, 4800, 9600 baudios.
    Las velocidades de transmisión y recepción pueden elegirse independientemente mediante puentes situados en el bloque lógico de elementos CID 7205.M1 ЛБ (véase el elemento ХА11, apéndice 13);
22) modos de funcionamiento:
    - **Línea (computadora).** Los caracteres pulsados en el teclado se transmiten a la línea de salida y desde la línea a la pantalla del monitor;
    - **Impresión.** Al dispositivo de impresión se transmiten los caracteres alfanuméricos almacenados en la memoria del videoterminal.

---

## Página 7 (PDF 7) — Página impresa 6

![Escaneo de la página impresa 6](imagenes/Manual_usuario/pagina-007.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 6

23) formas de funcionamiento:
    - **Normal.** La velocidad de desplazamiento de la información hacia arriba (ROLL-UP) se determina al recibir el comando «Nueva línea» (LF);
    - **Recepción controlada (HOLD SCREEN MODE).** El desplazamiento de la información lo controla el operador mediante la tecla СБТ (SCROLL);
24) salida directa al dispositivo de impresión: interfaz IRPR MM SM EVM 012-77. Dispositivos de impresión alfanuméricos y teclados. Requisitos para la salida IRPR y NM MPK según VT 29-80;
25) base de elementos: TTL (SIS, BIS, MIS) y MOS (canal N, BIS);
26) alimentación monofásica (49–61) Hz, (187–242) V;
27) potencia aparente consumida: 100 VA;
28) dimensiones:
    - altura: 480 mm
    - anchura: 462 mm
    - profundidad: 655 mm;
29) masa: 20 kg;

### 2.2. Команды алфавитно-цифрового режима (Comandos del modo alfanumérico)

En esta sección se describen los distintos comandos de control que actúan sobre el videoterminal conforme a la tabla de juegos de caracteres según ST SEV 356-76, así como otros comandos que se generan pulsando determinadas teclas, tales como:

teclas de desplazamiento del cursor: ВК (СК), НС (LF), ВШ (BS), ПЧ (COPY), tabulación (НТ), o un conjunto de teclas distintas mediante УС (CTRL) y AP-2 (ESC).

Tales comandos pueden dividirse en dos grupos:

- Comandos directos y
- Secuencias de control AP-2

---

## Página 8 (PDF 8) — Página impresa 7

![Escaneo de la página impresa 7](imagenes/Manual_usuario/pagina-008.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 7

### 2.2.1. Прямые команды (Comandos directos) (véase apéndice 14)

**1) Звонок (BEL) — Campana:** activa una vez una señal sonora. Se genera pulsando las teclas CTRL y G.

**2) Возврат на шаг (BS) — Retroceso de un paso:** desplaza el cursor a la posición situada a la izquierda, salvo cuando el cursor está en la primera columna, en cuyo caso permanece inmóvil. Se genera pulsando las teclas CTRL y H, o la tecla BS.

**3) Табуляция (HT) — Tabulación:** desplaza el cursor a la derecha hasta la posición de la primera parada de tabulación, salvo cuando el cursor está en la última columna, en cuyo caso no se desplaza. Se genera pulsando las teclas CTRL e I, o la tecla `--->I`.

**4) Новая строка (LF) — Nueva línea:** desplaza el cursor a la línea siguiente de la misma columna. Si el cursor está en la última línea de la pantalla, se produce el desplazamiento hacia arriba de toda la información en una línea, «ROLL-UP». Se genera pulsando las teclas CTRL y J, o la tecla `<---'`.

**(RGM)** — Salida del modo gráfico («RESET GRAPHIC MODE»). Si el dispositivo está en modo gráfico, se interpreta como salida del modo gráfico. En caso contrario, se ejecuta el comando de Nueva línea.

**5) Возврат курсора (CR) — Retorno del cursor:** desplaza el cursor a la posición inicial de la línea. Se genera pulsando las teclas CTRL y M, o la tecla `I<---`.

**6) Вход в графический режим (SGM) — Entrada en modo gráfico:** realiza la entrada en modo gráfico («SET GRAPHIC MODE»). Se genera pulsando las teclas CTRL y P.

**7) XON (DC1):** se utiliza cuando es necesario reanudar la transmisión de información entre la computadora y el videoterminal. Se genera pulsando las teclas CTRL y Q.

---

## Página 9 (PDF 9) — Página impresa 8

![Escaneo de la página impresa 8](imagenes/Manual_usuario/pagina-009.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 8

**8) XOFF (DC3):** se utiliza cuando es necesario interrumpir la transmisión de información entre la computadora y el videoterminal. La transmisión se retiene hasta el comando «XON», que solicita su reanudación. Se genera pulsando las teclas CTRL y S.

**9) AP-2 (ESC):** sirve para interpretar el signo específico que le sigue, con el fin de ampliar el conjunto de comandos o funciones (véase §2.2.2 y apéndice 4). Se genera pulsando las teclas CTRL y `[`, o la tecla ESC.

### 2.2.2. Последовательности AP-2 (ESC) (Secuencias AP-2)

Véase el apéndice 4. Breve descripción de las secuencias AP-2.

| Código | Función |
|---|---|
| **1) AP-2 A** | Desplaza el cursor una línea hacia arriba, salvo cuando se encuentra en la línea más alta de la pantalla, donde permanece inmóvil. |
| **2) AP-2 B** | Desplaza el cursor una línea hacia abajo, salvo cuando se encuentra en la última línea de la pantalla, donde permanece inmóvil. |
| **3) AP-2 C** | Desplaza el cursor una columna a la derecha, siempre que no se encuentre en la posición extrema derecha; en tal caso, el cursor permanece en el mismo lugar. |
| **4) AP-2 D** | Desplaza el cursor una posición a la izquierda. Realiza la misma función que el comando «Retroceso de un paso» (BS). |
| **5) AP-2 E** | Borrado. Secuencia utilizada para borrar el contenido de toda la pantalla y situar el cursor en la esquina superior izquierda de la pantalla. |
| **6) AP-2 F** | Entra en el juego de símbolos gráficos. Activa el juego de símbolos gráficos (véase apéndice 11). |

---

## Página 10 (PDF 10) — Página impresa 9

![Escaneo de la página impresa 9](imagenes/Manual_usuario/pagina-010.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 9

| Código | Función |
|---|---|
| **7) AP-2 G** | Salida del juego de símbolos gráficos. Desactiva el juego de símbolos gráficos. |
| **8) AP-2 H** | Desplaza el cursor a la posición superior izquierda extrema de la pantalla («HOME»). |
| **9) AP-2 I** | Desplaza el cursor una línea hacia arriba; si se encuentra en la primera línea, se ejecuta el desplazamiento de toda la información de la pantalla una línea hacia abajo, «ROLL DOWN». |
| **10) AP-2 J** | Borra la pantalla. Borra toda la información desde la posición del cursor hasta el final de la pantalla. |
| **11) AP-2 K** | Borra la línea. Borra toda la información desde la posición del cursor hasta el final de la línea. |
| **12) AP-2 V** | Imprime la línea del cursor. Al recibir esta secuencia, se transmiten al dispositivo de impresión todos los caracteres de la línea del cursor. Si el dispositivo de impresión está desconectado, esta secuencia se ignora. |
| **13) AP-2 W** | Paso a impresión directa. Al recibir esta secuencia, todos los caracteres procedentes del teclado o de la computadora se transmiten directamente al dispositivo de impresión sin aparecer en la pantalla. Si el dispositivo de impresión no está conectado, esta secuencia se ignora. |
| **14) AP-2 X** | Salida de la impresión directa. Al recibir esta secuencia cesa el trabajo en el modo de impresión directa. |
| **15) AP-2 Y** | Direccionamiento del cursor. Mediante esta secuencia se puede situar el cursor en cualquier posición requerida. Tras ella deben seguir otros dos caracteres, donde el primero indica la línea desde 40 (octal), que corresponde a la primera línea, hasta 67, que corresponde a la última línea; el segundo carácter indica la co- |

---

## Página 11 (PDF 11) — Página impresa 10

![Escaneo de la página impresa 10](imagenes/Manual_usuario/pagina-011.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 10

| Código | Función |
|---|---|
| *(cont. AP-2 Y)* | —lumna: desde 40 (octal), que corresponde a la primera columna, hasta 157, que corresponde a la última columna (véase apéndice 4). Normalmente, procede de la computadora. |
| **16) AP-2 Z** | Solicitud de identificación del videoterminal. Cuando el videoterminal recibe esta secuencia de la computadora, responde con una secuencia de identificación de tres caracteres que determina las características y potencialidades del videoterminal, a fin de que el software pueda determinar las posibilidades disponibles. Además, esta secuencia de identificación permite a la computadora averiguar la presencia o ausencia de dispositivo de impresión. La secuencia de identificación es la siguiente: `AP 2/K` si el videoterminal no tiene dispositivo de impresión; `AP2/L` si el videoterminal tiene dispositivo de impresión. |
| **17) AP-2 [** | Entrada en recepción controlada. Esta secuencia se utiliza para establecer el videoterminal en el modo de recepción controlada («HOLD SCREEN MODE»). |
| **18) AP-2 \\** | Sale de la recepción controlada. Secuencia utilizada para salir del modo de recepción controlada. |
| **19) AP-2 ]** | Impresión de pantalla. Esta secuencia realiza la transmisión, desde el principio hasta el final, de la información al dispositivo de impresión de caracteres que está conectado directamente al videoterminal. Este modo puede interrumpirse pulsando la tecla ЗБ (DELETE). Si no hay dispositivo de impresión conectado, esta secuencia se ignora. |
| **20) AP-2 ^** | Entrada en autoimpresión. Tras recibir esta secuencia, cada vez que el cursor se desplaza hacia abajo se transmiten al dispositivo de impresión los caracteres que aparecen en las líneas situadas entre la línea del cursor y |

---

## Página 12 (PDF 12) — Página impresa 11

![Escaneo de la página impresa 11](imagenes/Manual_usuario/pagina-012.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 11

| Código | Función |
|---|---|
| *(cont. AP-2 ^)* | —su nueva posición (ambas líneas inclusive). Si el dispositivo de impresión no está conectado, esta secuencia se ignora. |
| **21) AP-2 _** | Salida de la autoimpresión. Al recibir esta secuencia el videoterminal sale del modo de autoimpresión. |
| **22) AP-2 a** | Borrado. Secuencia utilizada para borrar el contenido de toda la pantalla y situar el cursor en la esquina superior izquierda de la pantalla. |
| **23) AP-2 b** | Inicialización. Esta secuencia permite restaurar las condiciones iniciales de funcionamiento del dispositivo. |
| **24) AP-2 c** | Activa la alarma. Secuencia utilizada para iniciar el funcionamiento de la alarma sonora y visual continua e intermitente. |
| **25) AP-2 d** | Desactivación de la alarma. Secuencia mediante la cual se detiene la acción de la alarma sonora y visual. |

### 2.3. Команды графического режима (Comandos del modo gráfico) (véase apéndice 15)

**1) Вход в графический режим (SGM) — Entrada en modo gráfico.** Mediante este comando se realiza la entrada en modo gráfico. La entrada en este modo es por software. Se genera pulsando las teclas CTRL y P.

**2) Выход из графического режима (RGM) — Salida del modo gráfico.** Mediante este comando se realiza la salida del modo gráfico. La salida del modo es por software. La salida se produce pulsando la tecla LF.

**3) Разрешить отображение — Permitir la visualización.** Mediante este comando se permite la visualización gráfica en la pantalla. Se genera pulsando la tecla ПРОБЕЛ (espacio).

**4) Запретить отображение — Prohibir la visualización.** Bloquea la imagen gráfica en la pantalla del monitor. Se genera con el símbolo `!`.

---

## Página 13 (PDF 13) — Página impresa 12

![Escaneo de la página impresa 12](imagenes/Manual_usuario/pagina-013.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 12

*Continuación de §2.3, comandos del modo gráfico:*

**5) Инверсия отображения — Inversión de la visualización.** Mediante este comando se forma una visualización gráfica directa o inversa en la pantalla. Puede ser una imagen oscura sobre fondo claro o una imagen clara sobre fondo oscuro. Se genera con el símbolo `#`.

**6) Включить графический курсор — Activar el cursor gráfico.** Mediante este comando se permite la formación del cursor gráfico en forma de cruz intermitente. Se genera con el símbolo `Й`.

**7) Выключить графический курсор — Desactivar el cursor gráfico.** Mediante este comando se prohíbe la visualización del cursor gráfico en la pantalla. Se genera con el símbolo `%`.

**8) Включить точку — Activar el punto.** Mediante este comando se enciende un punto en la posición indicada por el cursor gráfico (en la posición actual según los ejes de coordenadas). Los desplazamientos posteriores se realizan con el punto encendido mientras el comando está establecido. Se genera con el símbolo `&`.

**9) Погасить точку — Apagar el punto.** Mediante este comando se apaga el punto en la posición indicada por el cursor gráfico o en la posición actual según los ejes de coordenadas. Los desplazamientos posteriores se realizan sin encender el punto. Se genera con el símbolo `'`.

**10) Стереть содержимое экрана — Borrar el contenido de la pantalla.** Mediante este comando se borra la imagen gráfica de la pantalla. Para ello se escriben códigos cero en las celdas de la memoria de refresco (DRAM). Se genera con el símbolo `"`.

**11) Команды перемещений текущей позиции по осям координат — Comandos de desplazamiento de la posición actual por los ejes de coordenadas:**

- **Перемещение по +X — Desplazamiento por +X.** Se desplaza a la distancia de un punto hacia la derecha. Si la posición actual se encuentra en la posición extrema derecha de la pantalla, la posición siguiente estará en la primera posición izquierda de la pantalla, conservando el valor del eje Y. Se genera con el símbolo `(`.
- **Перемещение по −X — Desplazamiento por −X.** Se desplaza a la distancia de un punto hacia la izquierda. Si la posición actual se encuentra en la posición extrema izquierda de la pantalla, la posición siguiente estará en la última posición derecha de la pantalla, conservando el valor del eje Y. Se genera con el símbolo `)`.

---

## Página 14 (PDF 14) — Página impresa 13

![Escaneo de la página impresa 13](imagenes/Manual_usuario/pagina-014.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 13

*Continuación de §2.3.11:*

- **Перемещение по +X +Y — Desplazamiento por +X +Y.** Desplazamiento a 45 grados, hacia arriba y a la derecha, a la distancia de un punto en diagonal. Si el punto anterior se encontraba en la posición superior extrema derecha o arriba, el punto actual aparecerá en la primera posición izquierda o abajo de la pantalla. Se genera con el símbolo `*`.
- **Перемещение по −X −Y — Desplazamiento por −X −Y.** Desplazamiento a 45 grados, hacia abajo y a la izquierda, a la distancia de un punto en diagonal. Si el punto anterior se encontraba al principio de la posición izquierda o abajo, el punto actual aparecerá en la posición extrema derecha o arriba de la pantalla. Se genera con el símbolo `+`.
- **Перемещение по +Y — Desplazamiento por +Y.** Se desplaza a la distancia de un punto hacia arriba. Si el punto anterior se encontraba en la posición extrema izquierda de la pantalla, la posición siguiente estará en la posición extrema inferior de la pantalla, conservando los valores del eje X. Se genera con el símbolo `,`.
- **Перемещение по −Y — Desplazamiento por −Y.** Se desplaza a la distancia de un punto hacia abajo. Si el punto anterior se encontraba al principio de la posición extrema inferior de la pantalla, la posición siguiente estará al principio de la posición superior de la pantalla, conservando los valores del eje X. Se genera con el símbolo `-`.
- **Перемещение по −X +Y — Desplazamiento por −X +Y.** Desplazamiento a 45 grados, hacia arriba y a la izquierda, a la distancia de un punto en diagonal. Si el punto anterior se encontraba al principio de la posición izquierda o arriba, el punto actual aparecerá en la posición extrema derecha de la pantalla o abajo. Se genera con el símbolo `.`.
- **Перемещение по +X −Y — Desplazamiento por +X −Y.** Desplazamiento a 45 grados, hacia abajo y a la derecha, a la distancia de un punto en diagonal. Si el punto anterior se encontraba en la posición extrema derecha o abajo, el punto actual aparecerá en la posición extrema izquierda de la pantalla o arriba. Se genera con el símbolo `/`.

**12) Прямое позиционирование графического курсора — Posicionamiento directo del cursor gráfico.**

Por el eje X hay en la pantalla 512 puntos, divididos en 32 grupos de 16 puntos cada uno, de izquierda a derecha. Por el eje Y hay 256 puntos, divididos en 16 grupos de 16 puntos cada uno. La posición del cursor en cualquiera de las coordenadas se determina por dos parámetros: el grupo y el punto dentro del grupo. El posicionamiento del cursor se realiza mediante la emisión de un comando de posicionamiento del punto, o de un comando de posicionamiento del grupo, o de ambos, según el caso. La tabla de comandos se da en el apéndice 16.

### 2.4. Другие характеристики (Otras características)

**1) Контрольный патрон отображения — Patrón de visualización de control:** se selecciona mediante un microconmutador en el bloque lógico `CID 7205.M1 ЛБ` (véase apéndice 13, elemento ХА1). Se utiliza para el ajuste del monitor.

---

## Página 15 (PDF 15) — Página impresa 14

![Escaneo de la página impresa 14](imagenes/Manual_usuario/pagina-015.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 14

*Continuación de §2.4:*

**2) Показатели надежности — Indicadores de fiabilidad:**

| Indicador | Valor |
|---|---:|
| Наработка на отказ (tiempo medio entre fallos) | 7000 h |
| Среднее время восстановления работоспособности (tiempo medio de restablecimiento) | 0,5 h |
| Время на обслуживание (tiempo de mantenimiento) | 1 h |
| Средний срок службы (vida útil media) | 10 años |

**3) Уровни шума, генерируемого видеотерминалом — Niveles de ruido generados por el videoterminal**

**Таблица 1. Максимальный шум, генерируемый видеотерминалом** *(Ruido máximo generado por el videoterminal)*

| Magnitud medida | 0,15–0,5 MHz | 0,5–2,5 MHz | 2,5–30 MHz | 30–300 MHz |
|---|---:|---:|---:|---:|
| Напряжение помех (дБ) — Tensión de la interferencia (dB) | 80 | 74 | 66 | — |
| Напряженность поля помех (дБ) — Intensidad del campo de interferencia (dB) | 60 | 54 | 46 | 46 |

*Nota:* la tensión (intensidad de campo) correspondiente a «0» dB es igual a 1 µV (1 µV/m).

**4) Слышимый шум, генерируемый видеотерминалом:** не более 55 дБ (А), на расстоянии до 1 м — *ruido audible generado por el videoterminal: no más de 55 dB (A), a una distancia de hasta 1 m.*

### 3. Комплект поставки (Conjunto de suministro)

| N.º | Código | Denominación | Cant. | Nota |
|---:|---|---|---:|---|
| 1 | `CID 7205.M1-00-00-00-00` | Алфавитно-цифровой видеотерминал с графическим режимом, имеющий в своем составе: *(videoterminal alfanumérico con modo gráfico, que incluye:)* | 1 | |
| | `iec 7001-00-00` *(lectura dudosa)* | Монитор (monitor) | 1 | |
| | `CID 7205.M1-01-00-00-00` | Логический блок (bloque lógico) | 1 | |
| | `CID 7205-00-01-00-00` | Клавиатура (teclado) | 1 | |
| | `CID 7205.M1-00-00-01-00` | Жгут панель-монитор (mazo panel-monitor) | 1 | |
| 2 | | Комплект ЗИП (см. приложение 17) — *Juego de repuestos y herramientas (ZIP)* | 1 | |
| 3 | | Комплект эксплуатационных документов (см. Ведомость эксплуатационных документов) `CID 7205.M1 ЭД` — *Juego de documentación de uso (véase la Lista de documentación de uso)* | 1 | |
| 4 | | Упаковка (embalaje) | 1 | |

---

## Página 16 (PDF 16) — Página impresa 15

![Escaneo de la página impresa 15](imagenes/Manual_usuario/pagina-016.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 15

## 4. Устройство и работа видеотерминала (Construcción y funcionamiento del videoterminal)

La ejecución constructiva del videoterminal tiene en cuenta los requisitos ergonómicos necesarios para su explotación cómoda y cumple la documentación normativa y técnica vigente.

La modularidad del videoterminal permite sustituir cualquier bloque, facilitando con ello las labores de reparación. Todos los bloques son constructivamente independientes y en conjunto constituyen el artículo.

### 4.1. Режимы работы (Modos de funcionamiento)

#### 4.1.1. ЭВМ (Линия) — Computadora (Línea)

Mediante este modo se establece la interrelación entre el operador y el sistema utilizando el videoterminal, que mantiene una comunicación bidireccional. Existen dos tipos de interfaces de comunicación con la computadora:

- una variante: interfaz serie C2 e IRPS;
- otra variante: interfaz paralela IRPR.

#### 4.1.2. Печать (Impresión)

En este modo se transmiten al dispositivo de impresión los caracteres conforme al modo de impresión elegido. Si es necesario, se puede interrumpir la impresión pulsando la tecla ЗБ («DEL»), lo que hace salir al videoterminal de este modo de funcionamiento.

### 4.2. Формы работы с видеотерминалом (Formas de trabajo con el videoterminal)

#### 4.2.1. Нормальная (Normal)

En este modo, cada vez que llega el comando «nueva línea» (LF) y el cursor se encuentra en la última línea de la pantalla, la información se desplaza una línea hacia arriba, quedando libre la última línea para colocar en ella nueva información. El desplazamiento hacia arriba se produce con una rapidez que no permite al operador leer la información.

#### 4.2.2. Управляемый прием (Recepción controlada)

En este modo, la velocidad del desplazamiento hacia arriba la controla el operador mediante la tecla «SCROLL». Si el cursor está en la última línea y llega el comando «nueva línea» (LF), este no se ejecuta y la información en la pantalla permanece hasta pulsar la tecla «SCROLL»; si la tecla SHIFT no está pulsada, se produce el desplazamiento de una línea hacia arriba, desaparece la información de la primera línea y aparece nueva información en la última hasta el momento de recibir otro comando de nueva línea (SCROLL LINE).

---

## Página 17 (PDF 17) — Página impresa 16

![Escaneo de la página impresa 16](imagenes/Manual_usuario/pagina-017.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 16

*Continuación de §4.2.2:*

Si la tecla «ВР» (SHIFT) está pulsada, la pantalla se borra y se llena con información completamente nueva («SCROLL SCREEN»).

De este modo, el operador regula el desplazamiento de la información, conservándola en la pantalla durante el período de tiempo necesario.

Mediante los comandos XOFF y XON, el videoterminal solicita automáticamente la inhibición y la reanudación de la transmisión de información desde la computadora tantas veces como sea necesario automáticamente.

### 4.3. Методы передачи (Métodos de transmisión)

El videoterminal se comunica con la computadora mediante uno de los métodos siguientes:

**1) Последовательная передача — Transmisión serie:** el bloque lógico de la variante serie dispone de este método de transmisión. Con la interfaz C2, la transmisión se realiza bit a bit, de forma asíncrona, por lo que la información se desplaza de un lugar a otro en cualquier dirección. Consta del bit inicial START, de 7 u 8 bits de información cifrada, de un bit de paridad —para el caso de información de 7 bits— y de un bit de parada STOP, lo que en total representa 10 bits por cada carácter o comando. La velocidad dada en baudios determina la velocidad en caracteres por segundo.

Si en la recepción está establecido el control por paridad, este siempre se ignora.

Si en la recepción se detecta cualquier error, el carácter recibido se sustituye por un símbolo especial (letra T en imagen invertida). Véase apéndice 12, caracteres `7F` y `FF`.

La velocidad de transmisión es de 75 a 9600 baudios, y la transmisión puede realizarse directamente a una distancia de hasta 30 m o, mediante un módem, a distancias mayores utilizando la comunicación telefónica.

Para la interfaz IRPS es válido todo lo expuesto anteriormente respecto a C2, salvo que la transmisión con IRPS se realiza directamente a una distancia de 500 m mediante bucles de corriente. Dicha transmisión se efectúa conforme al material sobre la interfaz (acoplamiento) IRPS (NM MPK según VT 10-78).

---

## Página 18 (PDF 18) — Página impresa 17

![Escaneo de la página impresa 17](imagenes/Manual_usuario/pagina-018.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 17

**2) Параллельная передача — Transmisión paralela:** el bloque lógico de la variante paralela dispone de esta forma de transmisión. Se realiza con 8 bits, incluido el bit de paridad. En el dispositivo se generan señales específicas conforme a MM SM EVM 013-77 para IRPR.

La distancia máxima entre el videoterminal y la computadora con este tipo de enlace alcanza 15 m.

### 4.4. Описание сигналов передачи (Descripción de las señales de transmisión)

#### 4.4.1. Последовательная передача (Transmisión serie)

**а) Выходные сигналы последовательного интерфейса (С2), как сигналы данных, так и управления, к модему — Señales de salida de la interfaz serie (C2), tanto de datos como de control, hacia el módem.**

Tales señales son:

- **Схема 102. Заземление сигнала — Circuito 102. Puesta a tierra de la señal.**
- **Схема 103. Передача данных — Circuito 103. Transmisión de datos.** Esta señal lleva al módem las señales que deben transmitirse por el canal de datos a niveles de ±12 V.
- **Схема 104. Прием данных — Circuito 104. Recepción de datos.** Esta señal lleva al videoterminal las señales procedentes de la línea de datos con niveles de ±12 V.
- **Схема 105. Запрос передачи — Circuito 105. Solicitud de transmisión.** Esta señal controla la función «Transmisión por el canal de datos»; se encuentra en estado activo cuando tiene +12 V. Con −12 V será «no hay transmisión por el canal de datos».
- **Схема 106. Готов к передаче — Circuito 106. Listo para transmitir.** Indica al videoterminal que el módem está dispuesto a realizar la transmisión por el canal de datos: la condición +12 V indica disponibilidad.
- **Схема 107. Устройство готово для данных — Circuito 107. Dispositivo listo para datos.** Indica que el circuito de conversión de señales del módem está conectado a la línea (+12 V). La condición −12 V indica la ausencia de tal conexión.
- **Схема 108/1 Подключение устройства данных к линии — Circuito 108/1 Conexión del dispositivo de datos a la línea.** La condición +12 V conecta los circuitos de conversión de señales a la línea. La condición −12 V desconecta dichas señales.
- **Схема 109. Детектор сигналов линии, полученных по каналу данных — Circuito 109. Detector de las señales de línea recibidas por el canal de datos.** La condición +12 V indica que las señales recibidas por el módem de línea están dentro de las especificaciones correspondientes.

---

## Página 19 (PDF 19) — Página impresa 18

![Escaneo de la página impresa 18](imagenes/Manual_usuario/pagina-019.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 18

- **Схема 118. Передача данных по каналу возврата — Circuito 118. Transmisión de datos por el canal de retorno.** Equivalente a la señal 103, pero aplicada al canal de retorno.
- **Схема 119. Прием данных по каналу возврата — Circuito 119. Recepción de datos por el canal de retorno.** Equivalente a la señal 104, pero aplicada al canal de retorno.
- **Схема 120. Запрос передачи по каналу возврата — Circuito 120. Solicitud de transmisión por el canal de retorno.** Equivalente a la señal 105, pero aplicada al canal de retorno.
- **Схема 121. Готовность канала возврата — Circuito 121. Disponibilidad del canal de retorno.** Equivalente a la señal 106, pero aplicada al canal de retorno.
- **Схема 122. Детектор сигналов линии, полученных каналом возврата — Circuito 122. Detector de señales de línea recibidas por el canal de retorno.** Equivalente a la señal 109, pero aplicada al canal de retorno.

**Примечание (Nota):** en el conector de la interfaz serie (C2) está incluida la señal de puesta a tierra correspondiente a las funciones del circuito 101 de la interfaz C2.

**б) Сигналами последовательного интерфейса ИРПС являются — Señales de la interfaz serie IRPS:**

- **ТХ+ Переданные данные — Datos transmitidos.** La señal indicada lleva los datos transmitidos a la entrada RX+ del dispositivo receptor.
- **ТХ− Переданные данные — Datos transmitidos.** La señal indicada lleva los datos transmitidos a la entrada RX− del dispositivo receptor.
- **RX+ Полученные данные — Datos recibidos.** Esta señal lleva al videoterminal los datos procedentes de la salida ТХ+ del dispositivo transmisor.
- **RX− Полученные данные — Datos recibidos.** La señal indicada lleva al videoterminal los datos procedentes de la salida ТХ− del dispositivo transmisor.

El transmisor y el receptor pueden elegirse como activos o pasivos (véase apéndice 13).

Mediante las señales anteriores se establece un bucle de corriente entre el videoterminal y la computadora para la comunicación entre ambos, utilizando 2 niveles digitales cuyos valores nominales son 0 mA y 20 mA. En el apéndice 8 se muestra la correspondencia entre las señales de las interfaces serie y los contactos del conector para la comunicación con la computadora.

---

## Página 20 (PDF 20) — Página impresa 19

![Escaneo de la página impresa 19](imagenes/Manual_usuario/pagina-020.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 19

#### 4.4.2. Параллельная передача (Transmisión paralela)

Las señales de la interfaz paralela (IRPR) son:

**а) Видеотерминал выполняет функции источника данных — El videoterminal desempeña las funciones de fuente de datos:**

| Señal | Descripción | Traducción |
|---|---|---|
| `S0 - S*` | Готовность выхода устройства. Видеотерминал готов. | Disponibilidad de la salida del dispositivo. El videoterminal está listo. |
| `SC - S*` | Стробирование данных устройства | Estrobación de los datos del dispositivo |
| `AC - S*` | Запрос внешнего приемника | Solicitud del receptor externo |
| `от DO - S*`<br>`до Db - S*` | Выходные данные (информация) | Datos de salida (información) |
| `DPO- S*` | Бит четности выходных данных изделия | Bit de paridad de los datos de salida del artículo |
| `S1 - S*` | Наличие бита четности выходных данных изделия | Presencia del bit de paridad de los datos de salida del artículo |
| `S` | Заземление корпуса | Puesta a tierra del chasis |
| `Z` | Заземление сигнала | Puesta a tierra de la señal |

**б) Видеотерминал в роли приемника данных — El videoterminal como receptor de datos:**

| Señal | Descripción | Traducción |
|---|---|---|
| `AD - A*` | Готовность ввода изделия. Видеотерминал готов. | Disponibilidad de la entrada del artículo. El videoterminal está listo. |
| `AC - A*` | Запрос ввода изделия. | Solicitud de entrada del artículo. |
| `SC - A*` | Стробирование данных ввода изделия. | Estrobación de los datos de entrada del artículo. |
| `от DO - A*`<br>`до Db - A*` | Данные ввода в изделие | Datos de entrada al artículo |
| `A1 - A*` | Ошибка четности данного, подаваемого на вход изделия | Error de paridad del dato suministrado a la entrada del artículo |
| `S1 - A*` | Наличие бита четных данных, поступающих на вход изделия. | Presencia del bit de paridad de los datos que llegan a la entrada del artículo. |
| `S2 - A*` | Запрос «Внимание» (тревога) | Solicitud «Atención» (alarma) |
| `S` | Заземление корпуса | Puesta a tierra del chasis |
| `Z` | Заземление сигнала | Puesta a tierra de la señal |

**Примечание (Nota):** los niveles de las señales corresponden a los niveles de los circuitos integrados lógicos de tipo TTL:

- «1» lógico: 2 V – 5,25 V
- «0» lógico: 0 V – 0,8 V

Las señales `S` y `Z` son comunes para las condiciones del videoterminal tanto en funciones de fuente como en funciones de receptor.

En el apéndice 9 se muestra la correspondencia entre las señales de la interfaz paralela y los contactos del conector para la comunicación con la computadora.

---

## Página 21 (PDF 21) — Página impresa 20

![Escaneo de la página impresa 20](imagenes/Manual_usuario/pagina-021.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 20

### 4.5. Описание сигналов печати (Descripción de las señales de impresión)

A continuación se indican las señales de comunicación con el dispositivo de impresión:

| Señal | Descripción | Traducción |
|---|---|---|
| `A0 - S1*` | Готовность печатающего устройства | Disponibilidad del dispositivo de impresión |
| `A2 - S1*` | Сбой в устройстве | Fallo en el dispositivo |
| `A3 - S1*` | Буфер не заполнен | Búfer no lleno |
| `A4 - S1*` | Конец бумаги | Fin del papel |
| `S1 - S1*` | Наличие бита четности | Presencia del bit de paridad |
| `SC - S1*` | Стробирование выходного данного | Estrobación del dato de salida |
| `от DO - S1*`<br>`до Db - S1*` | Выходные данные к печатающему устройству (информация) | Datos de salida hacia el dispositivo de impresión (información) |
| `DPO- S1*` | Бит четности выходных данных | Bit de paridad de los datos de salida |
| `Z` | Заземление сигнала | Puesta a tierra de la señal |

En el apéndice 10 se muestra la correspondencia entre las señales de la interfaz con el dispositivo de impresión y los contactos del conector correspondiente. El acoplamiento del dispositivo de impresión se facilita al instalar los puentes ХА2, ХА3 y ХА4 (véase apéndice 13).

### 4.6. Описание видеотерминала (Descripción del videoterminal)

Este videoterminal está creado sobre los principios de la técnica de barrido (TV), en la que el haz electrónico recorre la pantalla con un movimiento coordinado y periódico en ambos ejes, iluminando o no los puntos conforme a la información digital que recibe para ello. Aquí se utiliza el concepto de retícula para la división principal de la pantalla, lo que asegura un procesamiento más sencillo de la información. Para este videoterminal la retícula consta de 7 puntos horizontales por 10 verticales a la frecuencia de barrido vertical de 60 Hz, y de 7 puntos horizontales por 12 verticales a 50 Hz. En la fig. 1 puede verse un ejemplo de caracteres y símbolos a 60 Hz. La matriz de los caracteres alfanuméricos está compuesta de 6×8 puntos, y la matriz de los símbolos gráficos, de 7×8 puntos. La zona de la imagen gráfica en la pantalla consta de 512 puntos en horizontal y 256 puntos en vertical, lo que determina la zona del modo gráfico dentro de la pantalla útil. Para la descripción más sencilla, el videoterminal se subdivide en varios bloques funcionales, como puede observarse en la fig. 2.

**Bloques funcionales del videoterminal:**

- Клавиатура (Кл.) — Teclado
- Ввод/вывод (В/В) — Entrada/salida
- Центральный блок (БЦ) — Bloque central
- Блок графики (БГ) — Bloque gráfico
- Восстановление и синхронизация (ВС) — Restauración y sincronización
- Генератор знаков и отображения (ГЗО) — Generador de caracteres y visualización
- Монитор ТВ (МТВ) — Monitor de TV
- Источник питания (ИП) — Fuente de alimentación

---

## Página 22 (PDF 22) — Página impresa 21: Figura 1

![Escaneo de la página impresa 21: figura 1](imagenes/Manual_usuario/pagina-022.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 21

**РИС. 1. Формат знаков и символов** (*Fig. 1. Formato de caracteres y símbolos*)

La página contiene la figura 1: dos bloques de matrices de puntos (rejillas de 8 filas × 7 columnas por carácter, repetidas a lo largo de la página) en los que se muestra, mediante asteriscos, la matriz de puntos de caracteres y símbolos de ejemplo para 60 Hz. La figura se reproduce en el escaneo; no se transcriben celda por celda los puntos.

---

## Página 23 (PDF 23) — Página impresa 22: Figura 2

![Escaneo de la página impresa 22: figura 2](imagenes/Manual_usuario/pagina-023.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 22

**РИС. 2. Структурная схема видеотерминала СМ 7213.01** (*Fig. 2. Esquema estructural del videoterminal SM 7213.01*)

Diagrama de bloques (descripción de las conexiones indicadas en la figura):

- **КЛАВИАТУРА** (teclado) ↔ **ВВОД/ВЫВОД** (entrada/salida).
- **ВВОД/ВЫВОД** ↔ **К ЭВМ** (a la computadora), hacia arriba.
- **ВВОД/ВЫВОД** → **К ПЕЧАТАЮЩЕМУ УСТРОЙСТВУ** (al dispositivo de impresión), hacia la derecha.
- **ВВОД/ВЫВОД** ↔ **ЦЕНТРАЛЬНЫЙ БЛОК** (bloque central).
- **ЦЕНТРАЛЬНЫЙ БЛОК** ↔ **ГРАФИЧЕСКИЙ БЛОК** (bloque gráfico).
- **ЦЕНТРАЛЬНЫЙ БЛОК** ↔ **БЛОК ВОССТАНОВЛЕНИЯ И СИНХРОНИЗАЦИИ** (bloque de restauración y sincronización).
- **ГРАФИЧЕСКИЙ БЛОК** → **ГЕНЕРАТОР ЗНАКОВ И ОТОБРАЖЕНИЯ** (generador de caracteres y visualización).
- **БЛОК ВОССТАНОВЛЕНИЯ И СИНХРОНИЗАЦИИ** → **ГЕНЕРАТОР ЗНАКОВ И ОТОБРАЖЕНИЯ**.
- **ГРАФИЧЕСКИЙ БЛОК** → **БЛОК ВОССТАНОВЛЕНИЯ И СИНХРОНИЗАЦИИ**.
- **ЦЕНТРАЛЬНЫЙ БЛОК** → **ГЕНЕРАТОР ЗНАКОВ И ОТОБРАЖЕНИЯ** (línea de control).
- **ГЕНЕРАТОР ЗНАКОВ И ОТОБРАЖЕНИЯ** → **МОНИТОР** (monitor).
- **~220 В** → **ИСТОЧНИК ПИТАНИЯ** (fuente de alimentación) → **+24 В**, **+12 В**, **+5 В**, **−12 В**.

---

## Página 24 (PDF 24) — Página impresa 23

![Escaneo de la página impresa 23](imagenes/Manual_usuario/pagina-024.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 23

*Continuación de §4.6:*

La **Клавиатура** (teclado) es utilizada por el operador para introducir información y comandos especiales al videoterminal a través de entrada/salida.

El **Блок Ввода/вывода (В/В)** (bloque de entrada/salida) recibe información del teclado, de la computadora y del bloque central; además, transmite información a la computadora, al bloque central y al dispositivo de impresión.

El **Центральный блок (ЦБ)** (bloque central) realiza el intercambio de información con el bloque de entrada/salida, el bloque gráfico y el bloque de restauración y sincronización; entre sus funciones están el control de todo el intercambio del videoterminal con el entorno externo (operador, computadora o dispositivo de impresión), la conexión con el bloque gráfico, así como la gestión de todos los procesos que tienen lugar en el videoterminal, excepto la restauración de la imagen en pantalla.

El **Блок восстановления и синхронизации (БВС)** (bloque de restauración y sincronización) almacena los códigos de todos los caracteres que aparecen en la pantalla del monitor de TV; además, dicho bloque controla la restauración de la información y genera los impulsos de borrado y sincronización necesarios para el control del monitor de TV. Para ello, este bloque está interconectado con el bloque central y con el bloque de generación de caracteres y visualización.

El **Генератор знаков и отображения (ГЗО)** (generador de caracteres y visualización) convierte el código recibido del БВС en la información de vídeo necesaria para componer el carácter correspondiente; además, aquí se genera la información de visualización del cursor. Para cumplir sus funciones, el generador de caracteres y visualización recibe también otras señales del bloque de restauración y sincronización y, por último, transmite al monitor de TV las señales de vídeo y las señales de sincronización.

El **Графический блок (ГБ)** (bloque gráfico) es el puerto de salida del bloque central y se encarga de la decodificación de los distintos comandos del modo gráfico que recibe de la computadora o del teclado, y realiza la visualización de la información gráfica en pantalla y su regeneración. Para ello recibe señales del ЦБ y del БВС y transmite la señal de vídeo gráfica al ГЗО.

El **Монитор (МТВ)** (monitor) sirve para visualizar los caracteres almacenados en el БВС y la imagen gráfica del ГБ. Recibe señales únicamente del ГЗО.

El **Источник питания (ИП)** (fuente de alimentación) suministra las tensiones continuas requeridas para el funcionamiento de los circuitos integrados y demás componentes electrónicos que forman parte del videoterminal.

#### 4.6.1. Клавиатура (Кл) — Teclado

La generación de los códigos de los caracteres alfanuméricos, de los símbolos de comando y el control de los modos de funcionamiento del videoterminal se realizan comenzando por las teclas situadas en el teclado.

Al encender el videoterminal, el operador puede pulsar cualquier tecla para transmitirle la posición correspondiente a la tecla pulsada en la matriz del teclado, así como el estado de las señales «SHIFT» y «CTRL».

---

## Página 25 (PDF 25) — Página impresa 24

![Escaneo de la página impresa 24](imagenes/Manual_usuario/pagina-025.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 24

El paso a mayúsculas (registro superior) se realiza pulsando la tecla «LOCK» o manteniendo pulsada la tecla «SHIFT» (condición «SHIFT»). Cuando sea necesario pasar del registro superior al inferior, se suelta la tecla «LOCK».

En el apéndice 6 se muestra la disposición de las teclas del alfabeto latino.

En el apéndice 7 se muestra la disposición de las teclas del alfabeto cirílico-latino.

En la fig. 3 se muestra el esquema estructural del teclado, que consta de los siguientes bloques:

- Дешифратор рядов (decodificador de filas)
- Матрица клавиш (matriz de teclas)
- Схема «SHIFT» и «CTRL» (circuito «SHIFT» y «CTRL»).

El principio para determinar si está pulsada alguna tecla y qué carácter es se basa en el barrido secuencial de todas las filas de la matriz. En cada una de ellas se comprueban todas las columnas, buscando la intersección donde se encuentra la tecla pulsada.

Las señales de barrido proceden de la interfaz del teclado, y su estado indica cuál de las filas de la matriz de teclas será presentada.

Estas señales llegan al decodificador de filas (de 3 a 8), que pone en «0» la fila indicada; por tanto, si en esa fila hay una tecla pulsada, la columna correspondiente (y, por consiguiente, también la línea de retorno conectada a ella) se pondrá en «0», y esto será detectado por la interfaz del teclado, ya que la línea de retorno va a ella. Después de esto, la interfaz del teclado transmite las señales de barrido al estado siguiente para indicar el barrido de otra fila de la matriz, y en esa secuencia se ejecuta el ciclo de barrido, tras lo cual el proceso se repite desde el principio. Si tras dos ciclos de escaneo se confirma que la tecla detectada sigue pulsada, la interfaz del teclado conserva la fila y la columna correspondientes a la tecla junto con el estado de las señales «SHIFT» y «CTRL», y establece una señal para indicar al bloque central que se ha pulsado una tecla.

La generación del código se realiza mediante el programa interno.

#### 4.6.2. Блок Ввода/Вывода (В/В) — Bloque de entrada/salida

La figura 4 muestra el esquema estructural del bloque de entrada/salida, en el que se observan las interacciones de cada interfaz con el bloque central (ЦБ), con los demás bloques y dispositivos internos.

---

## Página 26 (PDF 26) — Página impresa 25: Figura 3

![Escaneo de la página impresa 25: figura 3](imagenes/Manual_usuario/pagina-026.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 25

**РИС. 3. Структурная схема клавиатуры** (*Fig. 3. Esquema estructural del teclado*)

- **ОТ ИНТЕРФЕЙСА КЛАВИАТУРЫ (ВВОД/ВЫВОД)** (desde la interfaz del teclado [entrada/salida]) → **СИГНАЛЫ РАЗВЕРТКИ** (señales de barrido) → **ДЕШИФРАТОР РЯДОВ** (decodificador de filas) → **МАТРИЦА КЛАВИШ 8×8** (matriz de teclas 8×8) → **ЛИНИЯ ВОЗВРАТА** (línea de retorno) → **К ИНТЕРФЕЙСУ КЛАВИАТУРЫ (ВВОД/ВЫВОД)**.
- **СХЕМА «SHIFT» И «CTRL»** → `SHIFT`, `CTRL`.

---

## Página 27 (PDF 27) — Página impresa 26: Figura 4

![Escaneo de la página impresa 26: figura 4](imagenes/Manual_usuario/pagina-027.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 26

**РИС. 4. Структурная схема ввода/вывода** (*Fig. 4. Esquema estructural de entrada/salida*)

Descripción del diagrama:

- En la parte superior: **ДЕШИФРОВКА ПОРТОВ ВВОДА/ВЫВОДА** (decodificación de los puertos de entrada/salida), conectada a las tres líneas horizontales: **ШИНА АДРЕСОВ** (bus de direcciones), **ШИНА УПРАВЛЕНИЯ** (bus de control) y **ШИНА ДАННЫХ** (bus de datos). A la izquierda, el bloque se conecta con **К ЦБ** (al bloque central).
- De los buses descienden conexiones a cuatro bloques:
  1. **ПАРАЛЛЕЛЬНЫЙ ИНТЕРФЕЙС ИРПР** (interfaz paralela IRPR) → **УПР** (control) y **ДАННЫЕ** (datos) → **ЭВМ**.
  2. **ПОСЛЕДОВАТ. ИНТЕРФЕЙС С2 И ИРПС** (interfaz serie C2 e IRPS) → **УПР** y **ДАННЫЕ** → **ЭВМ**.
  3. **ИНТЕРФЕЙС С ПЕЧАТ. УСТРОЙСТВОМ** (interfaz con el dispositivo de impresión) → **УПР** y **ДАННЫЕ** → **ПЕЧАТ. УСТР.** (dispositivo de impresión).
  4. **ИНТЕРФЕЙС С КЛАВИАТУРОЙ** (interfaz con el teclado) → **РАЗВЕРТ** (barrido), **ВОЗВРАТ** (retorno), `SHIFT`, `CTRL` → **КЛАВИАТУРА**.

---

## Página 28 (PDF 28) — Página impresa 27

![Escaneo de la página impresa 27](imagenes/Manual_usuario/pagina-028.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 27

*Continuación de §4.6.2:*

La entrada/salida consta de varios bloques principales:

- **Интерфейс с клавиатурой** (interfaz con el teclado) para la entrada de información procedente del teclado, del que recibe las líneas de retorno y las señales «SHIFT» y «CTRL», transmitiendo las señales de barrido.
  Tiene enlaces internos con los buses de direccionamiento, control y datos. Además, recibe del ЦБ la decodificación que lo habilita.
  Consta principalmente de un controlador de teclado.
- **Интерфейс с печатающим устройством** (interfaz con el dispositivo de impresión). Permite conectar el videoterminal a un dispositivo de impresión externo con el fin de imprimir los textos que aparecen en la pantalla. Con el dispositivo de impresión, la interfaz intercambia datos y se comunica internamente con el bus de direcciones, datos y control. Recibe del ЦБ la decodificación que lo habilita y transmite al ЦБ una señal de control que indica la disponibilidad para transmitir otro carácter al dispositivo de impresión.
  Consta principalmente de un puerto B, `DAU 255`.
- **Интерфейс для связи с ЭВМ** (interfaz para la comunicación con la computadora), dependiente de la variante utilizada por el usuario. El bloque lógico de la variante serie proporciona las interfaces serie C2 e IRPS, con las que se alcanza una serie de velocidades de transmisión seleccionables mediante puentes (véase apéndice 13, elemento ХА11) mediante línea directa a una distancia no mayor de 30 m (con C2) y no mayor de 500 m (con IRPS).
  La interfaz C2 puede transmitir a una distancia superior a 30 m utilizando la línea telefónica para la comunicación, para lo cual se requiere el uso de módems.
  Este bloque realiza el intercambio de señales y canales de control con el entorno externo (lo que en el caso de C2 sirve para el control del módem) y de señales y canales de información.
  Está internamente enlazado con el ЦБ mediante los buses de datos, direcciones y control, lo que permite el intercambio bidireccional de información. Envía sus solicitudes al ЦБ y recibe de él la decodificación que autoriza su funcionamiento. Estas interfaces e IRPR son mutuamente excluyentes.
  La interfaz serie consta principalmente de un puerto de la serie `U 251`.
  El bloque lógico de la variante con interfaz paralela presenta la interfaz IRPR, con cuyo uso se alcanza la mayor velocidad de transmisión. Se emplea cuando la distancia entre la computadora y el videoterminal no es superior a 15 m. La interfaz realiza el intercambio de señales de control y datos con la computadora. Este bloque tiene enlace interno con el ЦБ mediante los buses de datos, control y direcciones, lo que permite el intercambio de información con el ЦБ.

---

## Página 29 (PDF 29) — Página impresa 28

![Escaneo de la página impresa 28](imagenes/Manual_usuario/pagina-029.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 28

*Continuación de §4.6.2:*

Envía sus solicitudes al ЦБ y recibe de él la información decodificada que autoriza su funcionamiento. Además, recibe por el bus de direcciones la selección del puerto específico con el que realizará el intercambio.

La interfaz paralela consta principalmente de puertos paralelos de la serie `DAU 255`.

#### 4.6.3. Центральный блок (ЦБ) — Bloque central

En la figura 5 se muestra el esquema del ЦБ, que consta del procesador central (microprocesador `U80A`, generador de reloj y controlador del sistema), el circuito de interrupciones, el decodificador central y la memoria programable (ППЗУ) para almacenar el programa principal. El procesador central direcciona directamente, y también mediante el decodificador, los distintos circuitos integrados de memoria y puertos del videoterminal (la ППЗУ o la memoria de refresco [ОЗУ] del puerto de entrada/salida), y tras establecer la dirección en el bus de direcciones transmite el comando correspondiente (`MEMR`, `MEM W`, `I/OR`, `I/OW`) por el bus de control, con transferencia de información mediante el bus de datos en la dirección indicada por dicho comando. El procesador de control recibe, además, la señal de interrupción del circuito del mismo nombre. Cuando se produce una interrupción, el control del programa pasa a la dirección `38H` y se lee el bus de datos para determinar la fuente de la interrupción.

El circuito de interrupciones recibe las distintas solicitudes y genera la señal de interrupción para el procesador central; además, recibe la señal de disponibilidad del bloque gráfico, que no genera interrupción.

El decodificador recibe la dirección y el comando dado y transmite la señal de selección a la memoria o al puerto direccionado.

La memoria de programa es la memoria programable (ППЗУ) `У716`, donde se almacenan las instrucciones que componen el programa necesario para el funcionamiento correspondiente del videoterminal.

#### 4.6.4. Блок восстановления и синхронизации (БВС) — Bloque de restauración y sincronización

Este bloque consta de la memoria de refresco —controlador de restauración y sincronización—, generador, divisor de caracteres, formador del videopatrón y formador de sincronización y borrado (véase fig. 6).

La memoria de refresco (DRAM) consta del bloque de almacenamiento (`X114`), donde se guarda la información alfanumérica que aparece en la pantalla. Además, parte de ella se utiliza como memoria de datos, variables internas, pila del procesador central, búfer de caracteres y tabla de punteros.

---

## Página 30 (PDF 30) — Página impresa 29: Figura 5

![Escaneo de la página impresa 29: figura 5](imagenes/Manual_usuario/pagina-030.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 29

**РИС. 5. Структурная схема центрального блока** (*Fig. 5. Esquema estructural del bloque central*)

Descripción del diagrama:

- Tres buses horizontales: **ШИНА АДРЕСОВ** (bus de direcciones), **ШИНА УПРАВЛЕНИЯ** (bus de control) y **ШИНА ДАННЫХ** (bus de datos).
- Bloques: **ЦЕНТРАЛЬНЫЙ ПРОЦЕССОР** (procesador central), **ПРОГРАММНАЯ ПАМЯТЬ (ППЗУ)** (memoria de programa) y **ЦЕНТРАЛЬНЫЙ ДЕШИФРАТОР** (decodificador central), conectados a los buses; bajo el procesador central, **СХЕМА ПРЕРЫВАНИЯ** (circuito de interrupción).
- El decodificador central está enlazado con la memoria de programa y con los buses.
- Señales a la derecha:
  - **ДЕШИФРОВКА ПОРТОВ ВВОДА/ВЫВОДА** (decodificación de los puertos de entrada/salida);
  - **ДЕШИФРОВКА ПАМЯТИ ВОССТАНОВЛЕНИЯ (DMR)** (decodificación de la memoria de refresco [DMR]);
  - hacia la **СХЕМА ПРЕРЫВАНИЯ**: **ЗАПРОСЫ ПРЕРЫВАНИЯ** (solicitudes de interrupción) y **ГОТОВНОСТЬ ГБ (LG)** (disponibilidad del bloque gráfico [LG]).

---

## Página 31 (PDF 31) — Página impresa 30: Figura 6

![Escaneo de la página impresa 30: figura 6](imagenes/Manual_usuario/pagina-031.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 30

**РИС. 6. Структурная схема блока восстановления и синхронизации** (*Fig. 6. Esquema estructural del bloque de restauración y sincronización*)

Descripción del diagrama:

- Buses superiores: **ШИНА АДРЕСОВ**, **ШИНА УПРАВЛЕНИЯ**, **ШИНА ДАННЫХ**.
- Bloques: **ПАМЯТЬ ВОССТАНОВ.** (memoria de refresco), **КОНТРОЛЛЕР ВОССТАНОВ. И СИНХРОНИЗ.** (controlador de restauración y sincronización), **ФОРМИРОВАТЕЛЬ СИНХРОНИЗАЦИИ И СТИРАНИЯ** (formador de sincronización y borrado), **ФОРМИРОВАТЕЛЬ ВИДЕОПАТРОНА** (formador del videopatrón), **СИНХРОНИЗАТОР** (sincronizador) y **ДЕЛИТЕЛЬ ЗНАКОВ** (divisor de caracteres).
- A la izquierda, **ОТ ЦБ** (desde el bloque central): señales **DMR** (hacia la memoria de refresco) y **DPR** (hacia el controlador).
- Señales de salida:
  - **К ГБ** (al bloque gráfico): **HRT**, **VRT**, **FP**;
  - **К ГЗО** (al generador de caracteres y visualización): **SH**, **SV**, **BC**, **CC**, **SVP**, **LC**, **FC**, **FP**;
  - **К ЦБ** (al bloque central): **IR**.

---

## Página 32 (PDF 32) — Página impresa 31

![Escaneo de la página impresa 31](imagenes/Manual_usuario/pagina-032.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 31

*Continuación de §4.6.4:*

La memoria de refresco está conectada al bus de direcciones, al bus de datos y al bus de control, mediante los cuales se intercambian datos y señales de control con el bloque central y con el controlador de restauración y sincronización.

El controlador de restauración y sincronización (`U275`) se encarga de realizar la restauración de la información que aparece en la pantalla. Para ello se transmite al generador de caracteres y visualización el contenido del búfer interno, que contiene los caracteres de la línea que se restaura. Simultáneamente a este proceso se traslada por programa al segundo búfer del controlador, desde la memoria de refresco, el contenido de la línea siguiente que debe restaurarse. `U 275` intercambia señales de control y de información mediante el bus de direcciones, datos y control.

El generador de reloj es un oscilador realizado sobre un solo cristal de cuarzo y sirve de base de tiempo para la restauración y sincronización de la información visualizada en la pantalla.

La señal del generador de reloj (frecuencia de punto `FP`), además de ir al generador de caracteres y visualización (ГЗО) y al bloque gráfico, llega al divisor de caracteres, adquiriendo la frecuencia de caracteres (`FC`), que llega al controlador de restauración y sincronización, al formador del videopatrón, al circuito de retardo de indicadores y al generador de caracteres.

El controlador de restauración y sincronización utiliza la frecuencia de caracteres para gobernar el temporizador del búfer que contiene la información de la línea que se restaura; con cada impulso `FC` sale el código del carácter siguiente por las líneas `CC`, que se dirigen a `GCK`; además, se transmiten los bits de indicadores de campo al circuito de retardo. La frecuencia `FC` también llega al generador de reloj del sistema interno de contadores, compuesto por:

- а) Contador de caracteres en la línea;
- б) Contador de líneas en la línea;
- в) Contador de líneas en la pantalla.

A partir del primer contador se obtiene la frecuencia de barrido horizontal y los impulsos de borrado horizontal. Estas señales se dirigen al bloque gráfico. Cuando este contador completa su ciclo, el contador de líneas en la línea pasa al estado siguiente. El estado del contador de líneas en la línea se refleja siempre en las líneas `LC`, que se dirigen al formador del videopatrón y al ГЗО. Cuando este contador completa su ciclo, el contador de líneas en la pantalla pasa al estado siguiente, a partir del cual el contador recibe la frecuencia de barrido vertical y los impulsos de borrado vertical, que se dirigen al bloque lógico (ЛБ).

Por otra parte, `U 275` recibe directamente del ЦБ la señal de selección (`DPR`) y genera las señales de interrupción (`IR`), que se dirigen directamente al ЦБ para solicitar el llenado del búfer interno con la información de la línea siguiente, así como la aparición del fin de cuadro.

---

## Página 33 (PDF 33) — Página impresa 32

![Escaneo de la página impresa 32](imagenes/Manual_usuario/pagina-033.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 32

El formador del videopatrón recibe las señales `LC` y `FC` y forma con ellas la señal del videopatrón (`SVP`) para visualizar el patrón de control en la pantalla (véase apéndice 13, elemento ХА1). El formador de señales de sincronización y borrado recibe los impulsos de borrado horizontal y vertical de `U 275` y forma con ellos las señales de sincronización horizontal (`SH`) y de sincronización vertical (`SV`), que se transmiten al generador de caracteres y visualización.

### 4.6.5. Генератор знаков и отображения (ГЗО) — Generador de caracteres y visualización

En la fig. 7 se muestra el esquema del generador de caracteres y visualización, que consta de un generador de caracteres, un registro paralelo/serie y un formador de imagen monocromática. El generador de caracteres (memoria fija `У 716`) recibe el código del carácter para restaurar (`CC`) y el estado del contador de líneas en la línea (`LC`) que salen del БВС, representando la dirección de la celda donde está escrita la fila de la matriz correspondiente al carácter o símbolo gráfico situado en la posición por la que pasa el haz electrónico durante el barrido.

El contenido de esta celda se carga en el registro paralelo/serie con el impulso `FC` siguiente y sale en serie con cada `FP`, representando la información de vídeo del carácter en la línea explorada (véase fig. 1).

Al formador de imagen llega la señal `SVP`, que puede ser modificada por la información serie del registro paralelo/serie, recibiendo en este caso como `SCV` la señal del patrón de control. Además, recibe la señal de vídeo que sale del bloque gráfico.

En el monitor del videoterminal se transmiten la información digital de vídeo (`IVD`) y los impulsos de sincronización (`SH` y `SV`) por separado. En la fig. 8 se muestra el diagrama temporal de la señal de vídeo y de las sincronizaciones, con la precisión de los tiempos de barrido, borrado y sincronización, tanto horizontales como verticales.

#### 4.6.6. Графический блок (Bloque gráfico)

En la fig. 9 se presenta el esquema eléctrico del bloque gráfico, que consta de los siguientes bloques:

- bloque de intercambio;
- bloque de formación de la señal de vídeo gráfica;
- bloque de sincronización;
- bloque de control de memoria;
- bloque de memoria;
- bloque del contador de coordenadas;
- bloque de desplazamiento del inicio de la zona gráfica de la pantalla;
- bloque del registro de coordenadas;
- bloque del contador de posición del cursor gráfico.

---

## Página 34 (PDF 34) — Página impresa 33: Figura 7

![Escaneo de la página impresa 33: figura 7](imagenes/Manual_usuario/pagina-034.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 33

**Fig. 7. Esquema estructural del generador de caracteres y visualización** (РИС. 7. Структурная схема генератора знаков и отображения)

Descripción del diagrama:

- Por la izquierda, desde el **bloque de restauración y sincronización** (ОТ БЛОКА ВОССТАНОВЛЕНИЯ И СИНХРОНИЗАЦИИ), entran las señales **FP**, **FC**, **LC**, **CC**, **SVP**, **BC**, **SH** y **SV**.
- **Generador de caracteres** (ГЕНЕРАТОР ЗНАКОВ): recibe **LC** y **CC**; su salida va al **registro paralelo/serie** (ПАРАЛЛЕЛЬНО/ПОСЛЕДОВАТ. РЕГИСТР).
- **Registro paralelo/serie** (ПАРАЛЛЕЛЬНО/ПОСЛЕДОВАТ. РЕГИСТР): recibe **FP**, **FC** y la salida del generador de caracteres; su salida desciende hasta el **formador de vídeo** (ВИДЕОФОРМИРОВАТЕЛЬ).
- **Formador de vídeo** (ВИДЕОФОРМИРОВАТЕЛЬ): recibe también **SVP**, **BC**, **SH**, **SV** y la señal **VG** procedente del **bloque gráfico** (ОТ ГБ). A la derecha se indican las salidas hacia el monitor (**К МОНИТОРУ**): **IVD**, **SH** y **SV**; estas dos últimas se derivan directamente de las señales **SH** y **SV** de entrada.

---

## Página 35 (PDF 35) — Página impresa 34: Figura 8

![Escaneo de la página impresa 34: figura 8](imagenes/Manual_usuario/pagina-035.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 34

**Fig. 8. Formas de onda de la señal de sincronización y de la señal de vídeo** (РИС. 8. Формы волн сигнала синхронизации и видеосигнала)

Diagrama de tiempos con las señales `IVD*`, `SH*` y `SV*`; en ambos casos se marcan los tramos **borrado** (СТИРАНИЕ) y **exploración** (СКАНИРОВАНИЕ).

**a) Por horizontal** (а) По горизонтали:

| Rótulo impreso | Equivalencia |
|---|---|
| `2 TC` | `1,3 µs` |
| `8 TC` | `5 µs` |
| `22 TC` | `13,8 µs` |
| `80 TC` (exploración) | `50,3 µs` |
| `102 TC` (periodo de línea) | `64,1 µs` |

**b) Por vertical** (б) По вертикали:

| Rótulo impreso | 60 Hz | 50 Hz |
|---|---|---|
| `141 мкс`, `192 мкс` | Duraciones indicadas a la izquierda del diagrama | — |
| Exploración (СКАНИРОВАНИЕ) | `240 TH (15,38 мкс [sic] для 60 Гц)` | `288 TH (18,46 мкс [sic] для 50 Гц)` |
| Borrado vertical (СТИРАНИЕ) | `20 TH (1282 мс [sic] для 60 Гц)` | `24 TH (1538 мс [sic] для 50 Гц)` |
| Periodo de campo | `260 TH (16,67 мс для 60 Гц)` | `312 TH (20 мс для 50 Гц)` |

*Erratas del original en la fig. 8:* en los rótulos `240 TH` y `288 TH` se imprime «мкс» (microsegundos) donde corresponde «мс» (milisegundos): son 15,38 ms (60 Hz) y 18,46 ms (50 Hz). En `20 TH` y `24 TH` se imprime «мс» (milisegundos) donde corresponde «мкс» (microsegundos): son 1282 µs (60 Hz) y 1538 µs (50 Hz). Se conserva la transcripción literal de los rótulos (en ruso: `мс` = ms, `мкс` = µs, `Гц` = Hz) y se marca [sic]; los valores corregidos son coherentes con el periodo de línea de 64,1 µs (`102 TC`; TH = 64,1 µs). Los rótulos `260 TH` (16,67 ms) y `312 TH` (20 ms) están correctos.

---

## Página 36 (PDF 36) — Página impresa 35: Figura 9

![Escaneo de la página impresa 35: figura 9](imagenes/Manual_usuario/pagina-036.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 35

**Fig. 9. Esquema estructural del bloque gráfico** (РИС. 9. Структурная схема графического блока)

Descripción del diagrama:

- En la parte superior, tres buses horizontales: **bus de direcciones** (ШИНА АДРЕСОВ), **bus de control** (ШИНА УПРАВЛЕНИЯ) y **bus de datos** (ШИНА ДАННЫХ). A la izquierda, una línea vertical conduce al **bloque central** (К ЦБ).
- **Bloque de intercambio** (БЛОК ОБМЕНА): recibe los tres buses por arriba; por su izquierda envía la señal **LG** hacia el bloque central (К ЦБ); por su derecha pasa al **control de memoria gráfica** (УПРАВЛЕНИЕ ГРАФИЧЕСКОЙ ПАМЯТЬЮ) y por abajo al **registro de coordenadas** (РЕГИСТР КООРДИНАТ).
- **Bloque de sincronización** (БЛОК СИНХРОНИЗАЦИИ): recibe desde la derecha, del **bloque de restauración y sincronización** (ОТ БВС), las señales **FP**, **HRT** y **VRT**. De él salen: una línea que, por la izquierda, desciende hasta el **control de memoria gráfica** (УПРАВЛЕНИЕ ГРАФИЧЕСКОЙ ПАМЯТЬЮ); una flecha hacia abajo que entra en la **memoria gráfica** (ГРАФИЧЕСКАЯ ПАМЯТЬ); y una línea larga que, por la izquierda y luego hacia abajo, llega al **desplazamiento del inicio de la pantalla** (СДВИГ НАЧАЛА ЭКРАНА).
- **Control de memoria gráfica** (УПРАВЛЕНИЕ ГРАФИЧЕСКОЙ ПАМЯТЬЮ): recibe también por abajo señales del **registro de coordenadas** (РЕГИСТР КООРДИНАТ) y del **contador de coordenadas** (СЧЕТЧИК КООРДИНАТ); su salida pasa a la **memoria gráfica** (ГРАФИЧЕСКАЯ ПАМЯТЬ).
- **Memoria gráfica** (ГРАФИЧЕСКАЯ ПАМЯТЬ): su salida baja al **formador de vídeo** (ФОРМИРОВАТЕЛЬ ВИДЕО).
- **Registro de coordenadas** (РЕГИСТР КООРДИНАТ): pasa al **contador de coordenadas** (СЧЕТЧИК КООРДИНАТ); su base se une mediante una línea inferior con el **contador de posición del marcador** (СЧЕТЧИК ПОЗИЦИИ МАРКЕРА) (enlace sin flechas visibles).
- **Contador de coordenadas** (СЧЕТЧИК КООРДИНАТ): recibe por abajo el **desplazamiento del inicio de la pantalla** (СДВИГ НАЧАЛА ЭКРАНА) y por la derecha la línea larga procedente del bloque de sincronización; su salida va al **formador de vídeo** (ФОРМИРОВАТЕЛЬ ВИДЕО).
- **Contador de posición del marcador** (СЧЕТЧИК ПОЗИЦИИ МАРКЕРА): por arriba entra en el **formador de vídeo** (ФОРМИРОВАТЕЛЬ ВИДЕО).
- **Formador de vídeo** (ФОРМИРОВАТЕЛЬ ВИДЕО): recibe la **memoria gráfica**, el **contador de coordenadas** y el **contador de posición del marcador**; su salida es la señal **VG** hacia el **generador de caracteres y visualización** (К ГЗО).

---

## Página 37 (PDF 37) — Página impresa 36

![Escaneo de la página impresa 36](imagenes/Manual_usuario/pagina-037.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 36

*Continuación de §4.6.6 (bloque gráfico):*

A continuación se describen las funciones que realizan los bloques siguientes.

**Bloque de intercambio (БЛОК ОБМЕНА).** Este bloque realiza el intercambio de información entre el bloque gráfico (ГБ) y el bloque central (ЦБ) del bloque lógico del videoterminal. El bloque gráfico es el puerto de salida del bloque central (ЦБ); su dirección es `7BH`. En este bloque se decodifica el bit A2 del bus de direcciones del microprocesador 8080 y la señal `I/OW*` para formar la señal de selección del bloque gráfico. El bloque gráfico (ГБ) se conecta al bus de datos del sistema mediante el circuito integrado К 374 (СН 74374), que recibe la señal de selección. El bloque de intercambio está formado principalmente por el decodificador del grupo de comandos basado en el circuito integrado М155 (SN 74155), el decodificador de comandos de control —circuito integrado М 154 (SN 74154)—, disparadores y lógica combinada, donde se forma una estructura que determina el tipo de comando y genera los comandos de control para las distintas partes del bloque gráfico. El tiempo de ejecución de cada comando se determina según el tipo de comando. En este bloque se genera la señal de disponibilidad del bloque gráfico, que informa de la finalización de cada comando y también de la presencia o ausencia del bloque gráfico.

**Bloque de formación de la señal de vídeo gráfica (БЛОК ФОРМИРОВАНИЯ ГРАФИЧЕСКОГО ВИДЕОСИГНАЛА).** Contiene un registro de desplazamiento М 198 (SN 74198), que convierte el código procedente de la memoria y las señales del bloque de posición del cursor en un código serie de la señal de vídeo. El desplazamiento de la información se realiza de forma síncrona con la frecuencia de punto (`FP`), que llega del bloque lógico (ЛБ).

**Bloque de sincronización (БЛОК СИНХРОНИЗАЦИИ).** Contiene un registro de desplazamiento (М198), que recibe como impulso de sincronización la frecuencia de punto (`FP`) procedente del bloque lógico (ЛБ). En este bloque se forman las señales que controlan el funcionamiento de la memoria y del registro de desplazamiento del videoterminal. Además, se forma la señal `RAS` de la memoria.

**Bloque de control de la memoria (БЛОК УПРАВЛЕНИЯ ПАМЯТЬЮ).** Incluye multiplexores (4 circuitos integrados М153 y 1 circuito integrado М155), que conmutan los buses de direcciones del bloque de memoria por el lado del bloque contador de coordenadas y del registro de desplazamiento del videoterminal. En este bloque se generan también las direcciones de la memoria de acceso aleatorio (ОЗУ) y la señal `CAS` para cada ОЗУ.

**Bloque de memoria (БЛОК ПАМЯТИ).** Está formado por 8 memorias dinámicas de acceso aleatorio (ОЗУ) (Х 118), que almacenan la trama de la imagen gráfica en forma de datos escritos en la memoria. Capacidad de la memoria de refresco (память восстановления) del bloque gráfico: `16K × 8` bits.

---

## Página 38 (PDF 38) — Página impresa 37

![Escaneo de la página impresa 37](imagenes/Manual_usuario/pagina-038.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 37

*Continuación de §4.6.6:*

**Bloque contador de coordenadas (БЛОК СЧЕТЧИКА КООРДИНАТ).** Destinado a la regeneración de la imagen en la pantalla; consta de contadores de la posición actual de visualización en la pantalla (4 circuitos integrados М193).

**Bloque de desplazamiento de la zona gráfica (БЛОК СДВИГА ГРАФИЧЕСКОЙ ЗОНЫ).** El bloque está formado por contadores de desplazamiento de la zona gráfica por vertical y por horizontal. El contador de desplazamiento vertical del inicio de la zona gráfica (М 193) señala el límite superior de la zona de visualización gráfica, tomando como base `VRT`; el valor de transferencia de este contador permite el funcionamiento del contador de desplazamiento horizontal, que recibe el impulso de sincronización `FP` y marca el inicio horizontal de la zona de visualización gráfica a partir de `HRT`; para ello se utilizan 2 disparadores Т174 y 2 contadores decimales М192.

**Bloque registro de coordenadas (БЛОК РЕГИСТРА КООРДИНАТ).** Destinado a almacenar las coordenadas actuales X e Y, así como a modificar los contadores (4 contadores М193) en 8 direcciones. Consta de dos contadores independientes de coordenadas X e Y, que pueden contar en +1 y −1, por separado para cada coordenada. A estos contadores se aplican las salidas del codificador de coordenadas (шифратор координат), a cuyas entradas llegan distintos comandos decodificados de desplazamiento por los ejes y por las diagonales (con un ángulo de 45 grados respecto a los ejes X e Y). A continuación se presentan las 8 direcciones de desplazamiento: `+X`, `−X`, `+Y`, `−Y`, `+X+Y`, `−X−Y`, `+X−Y`, `−X+Y`.

**Bloque contador de posición del cursor gráfico (БЛОК СЧЕТЧИКА ПОЗИЦИИ ГРАФИЧЕСКОГО КУРСОРА).** Formado por: contadores de posición del cursor (4 contadores М193), decodificador de posición del cursor М155 y contador de la frecuencia de parpadeo del cursor (М193). Los contadores de posición del cursor realizan el conteo del movimiento del cursor gráfico. El decodificador de posición del cursor determina la posición exacta en la pantalla del cursor gráfico a partir de los contadores de posición del cursor y de las posiciones de los puntos en la pantalla. La información final de este bloque llega al sumador de la señal de vídeo.

---

## Página 39 (PDF 39) — Página impresa 38

![Escaneo de la página impresa 38](imagenes/Manual_usuario/pagina-039.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 38

### 4.6.7. Fuente de alimentación (Источник питания, ИП)

Para generar las tensiones de alimentación necesarias para el videoterminal se utiliza una fuente de alimentación conmutada, que produce las siguientes tensiones:

| Tensión | Corriente |
|---:|---:|
| +24 V | 1,2 A |
| +12 V | 100 mA |
| +5 V | 3,4 A |
| −12 V | 100 mA |

Para simplificar la descripción del funcionamiento de la fuente de alimentación, se divide en 4 bloques funcionales principales:

- filtro de línea, rectificador y filtrado;
- multivibrador de bloqueo (блокирующий вибратор);
- bloque de control;
- rectificadores y filtros de salida de corriente continua.

En las explicaciones siguientes, al mencionar los componentes, se hace referencia al esquema eléctrico de la fuente de alimentación.

**Filtro de línea, rectificador y filtrado (Линейный фильтр, выпрямитель и фильтрация).** La función principal de este bloque es eliminar la radiación electromagnética que puede emitirse a través del cable de alimentación de la fuente, así como rectificar y filtrar la tensión alterna de la red, lo que permite el funcionamiento con un nivel elevado de tensión continua.

El filtro de línea incluye los condensadores СА01, СА02, СА03 y la bobina de inductancia LA1, provista de núcleo de ferrita. El conjunto de rectificadores está formado por los diodos VD01, VD02, VD03, VD04 que, para absorber las interferencias pulsantes, llevan condensadores cerámicos conectados en paralelo, como: СА04, СА05, СА07 y СА08. El condensador СВ02, de capacidad 220 µF/450 V, es el filtro principal del puente rectificador. Con su ayuda se alcanza un nivel de tensión de corriente continua de aproximadamente 315 V.

La resistencia RA08 se utiliza para reducir la corriente, con el fin de proteger el condensador СВ02 y el puente rectificador en el momento de la conexión.

---

## Página 40 (PDF 40) — Página impresa 39

![Escaneo de la página impresa 39](imagenes/Manual_usuario/pagina-040.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 39

*Continuación de §4.6.7:*

**Multivibrador de bloqueo (Блокирующий вибратор).** Es el bloque principal del producto, ya que en él se encuentra el transistor conmutador VT5, que gobierna toda la potencia transmitida por el producto.

Al disponer de un circuito de realimentación positiva, genera una alta inestabilidad que le permite oscilar inmediatamente después de la conexión.

Forman parte del circuito los devanados del transformador ТВ1, cuyos terminales 1–4 y 5–8 constituyen respectivamente el devanado primario y el devanado de excitación de la base del transistor VT5.

El circuito formado por el condensador СА11 y la resistencia RA18 constituye un amortiguador de las oscilaciones del transistor VT5. La resistencia RA17 limita la corriente de emisor del transistor.

En el circuito del vibrador intervienen también los diodos VD06 y VD07 junto con los condensadores СА09 y СА10, utilizados como compensación, y la resistencia RA15, que limita la corriente de la base del transistor VT5. El condensador СВ03 está destinado al acoplamiento, y la resistencia RA16 polariza la base del transistor en el momento de la conexión.

**Bloque de control (Контрольный блок).** Este bloque controla la excitación de la base del transistor VT5, regula la tensión de salida (5 V) y limita la potencia transmitida por el producto reduciendo la excitación de la base del transistor VT5 en caso de que se produzcan cortocircuitos en alguna salida de corriente continua.

El bloque está formado principalmente por cuatro transistores VT1–VT4, dos diodos estabilizadores (diodos Zener) VE1 y VE2, así como el transformador ТВ2, en el que se forma la realimentación de la fuente de 5 V de corriente continua.

Mediante el devanado 1–3 del transformador ТВ2, el diodo VD5 y el condensador СВ01 se obtiene una tensión continua proporcional a la tensión de 5 V que aparece en las salidas 18(20)–17(19) del transformador ТВ1. En función de la tensión presente en el condensador СВ01 se produce la polarización del transistor VT1, que transmite la tensión continua desde el colector conforme a dicha polarización.

---

## Página 41 (PDF 41) — Página impresa 40

![Escaneo de la página impresa 40](imagenes/Manual_usuario/pagina-041.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 40

*Continuación de §4.6.7:*

Esta tensión, amplificada por el transistor VT2, se aplica a la base del transistor VT3, que controla la conductividad del transistor VT4. Se produce una deriva a tierra en función del grado de excitación de la base del transistor VT5, procedente del devanado que tiene los terminales 8–5 del transformador ТВ1. De este modo se controla la salida con tensión de 5 V.

La limitación de potencia se realiza por medio de la resistencia RA14, que conduce por ella la corriente de retorno al condensador СВ02 (corriente de emisor del transistor VT5), lo que provoca una tensión proporcional a dicha corriente. Cuando el producto funciona normalmente en el conjunto formado por el condensador СА06, las resistencias RA07, RA09 y RA10, y el diodo estabilizador VE2, existe una tensión continua inversamente proporcional a la tensión de salida, cuyo valor se encuentra entre 5 y 9 V.

Sobre esta tensión se superpone la tensión existente en la resistencia RA14, que tiene la misma forma que la corriente de emisor del transistor VT5, pero en forma inversa, con el fin de reducir la tensión en el diodo VE2 y, del mismo modo, reducir la excitación del transistor VT5 por la causa explicada anteriormente.

La función del diodo estabilizador VE2 es evitar que la tensión aplicada a la base del transistor VT3 sea demasiado alta y provoque el deterioro de la unión base-emisor, polarizada inversamente en este caso.

**Salida de corriente continua (Выход постоянного тока).** El producto tiene 4 valores de tensión de corriente continua, que se controlan mediante la tensión de 5 V y el acoplamiento magnético del transformador ТВ1.

Cada una de estas tensiones dispone de un rectificador y un filtro de alta frecuencia y de baja frecuencia, formados por bobinas de inductancia y condensadores correspondientes. En la salida de cada tensión se instala una resistencia que representa un pequeño porcentaje de la carga nominal y que garantiza el funcionamiento estable del producto sin carga externa.

---

## Página 42 (PDF 42) — Página impresa 41

![Escaneo de la página impresa 41](imagenes/Manual_usuario/pagina-042.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 41

### 4.6.8. Monitor (Монитор)

La descripción del monitor y de sus bloques funcionales se da en el Manual de uso del monitor (Руководство по эксплуатации монитора).

## 5. Instrucciones sobre medidas de seguridad (Указания по мерам безопасности)

**5.1.** Todas las partes del videoterminal que están bajo alta tensión están protegidas con un revestimiento que no permite el acceso a ellas.

**5.2.** Todas las conexiones y desconexiones de cables y conectores deben realizarse únicamente con el videoterminal apagado.

**5.3.** La carcasa del videoterminal debe estar conectada a la carcasa de otros sistemas y puesta a tierra junto con ellos.

**5.4.** El cable de alimentación del videoterminal debe conectarse a un conector tripolar, uno de cuyos polos está puesto a tierra.

**5.5.** Durante el mantenimiento del videoterminal, además de cumplir las normas de seguridad, es necesario observar lo siguiente:

- el videoterminal debe estar desconectado de la línea de alimentación.

**5.6.** Los requisitos de seguridad cumplen con la norma ST SEV 3743-82 (СТ СЭВ 3743-82).

## 6. Preparación para el trabajo (Подготовка к работе)

**6.1.** Antes de encender el videoterminal es necesario comprobar la conexión y puesta a tierra correctas de los mazos y cables. Véase el apéndice 19.

**6.2.** El dispositivo se enciende mediante el interruptor situado en el panel trasero del bloque lógico. Si el potenciómetro giratorio de brillo no está en la posición mínima (brillo nulo; véase apéndice 19), transcurridos menos de 30 s debe aparecer el cursor en la esquina superior izquierda de la pantalla. La pantalla está completamente limpia de caracteres.

---

## Página 43 (PDF 43) — Página impresa 42

![Escaneo de la página impresa 42](imagenes/Manual_usuario/pagina-043.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 42

*Continuación de §6:*

Si en el teclado del videoterminal se ilumina el indicador «связь» (enlace), ello indica que el videoterminal está listo para funcionar.

Si no ocurre lo descrito anteriormente, deben pulsarse simultáneamente las teclas «CTRL» y «RESET» para comprobar la normalización del funcionamiento del producto.

Debe señalarse que, mientras se realiza la comprobación interna de la memoria, en la pantalla aparece el videopatrón (видеопатрон). Si después de ello persiste la situación anormal, se suspende la preparación y se procede a la reparación del producto.

**6.3.** Si el videoterminal funciona con un dispositivo de impresión, se apaga el videoterminal y se acopla el conector del cable de interconexión del dispositivo de impresión al conector correspondiente del videoterminal (apéndice 19, elemento 7).

Después se enciende el videoterminal y se establece en las condiciones de trabajo con el teclado. A continuación se escribe un texto en la pantalla, se coloca el dispositivo de impresión en el modo «Линия» (Línea) y se pulsa la tecla «ПЧ» (COPY); como resultado, el texto presentado en la pantalla debe ser impreso por el dispositivo de impresión. Si esto no ocurre, es necesario comprobar los contactos y la sujeción de los conectores del cable de interconexión tanto en el panel del videoterminal como en el dispositivo de impresión, así como la posición del papel en el dispositivo de impresión en su modo de funcionamiento («Линия»). Una vez realizadas todas estas operaciones y aseguradas las condiciones necesarias, se pulsa de nuevo la tecla «ПЧ» (COPY), lo que debe provocar la impresión del texto escrito en la pantalla. Si tras todo lo expuesto no se realiza la impresión, se suspende la preparación y se repara el videoterminal.

## 7. Procedimiento de trabajo (Порядок работы)

### 7.1. Teclado (Клавиатура)

El teclado es utilizado por el operador para transmitir códigos a la computadora (ЭВМ) y constituye el único medio para realizar esta operación (véanse apéndices 6 y 7).

La mayoría de las teclas transmiten uno o varios códigos a la computadora (ЭВМ) directamente después de pulsarlas; sin embargo, existen algunas teclas que no transmiten códigos al pulsarlas (COPY, CTRL, LOCK, SCR, SHIFT, RESET). En estado pulsado, las teclas «CTRL», «LOCK» y «SHIFT» modifican los códigos transmitidos por otras teclas.

Cuando se pulsa una tecla que transmite código, el videoterminal genera un sonido que sirve de indicación al operador para comprobar que el código o códigos correspondientes a las teclas pulsadas se han transmitido a la computadora (ЭВМ). Si se pulsan simultáneamente dos teclas que transmiten código, los códigos correspondientes se transmitirán a la computadora (ЭВМ) en el orden en que fueron pulsadas.

---

## Página 44 (PDF 44) — Página impresa 43

![Escaneo de la página impresa 43](imagenes/Manual_usuario/pagina-044.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 43

*Continuación de §7.1:*

**1) Indicadores luminosos (Светящиеся указатели; светоизлучающие диоды LED).** En el teclado hay dos indicadores luminosos: uno de ellos desempeña la función de la señal «ВНИМАНИЕ» (ALARM) del videoterminal, y el otro —«СВЯЗЬ» (ENLACE)— indica la realización de la comunicación con la computadora (ЭВМ) cuando el videoterminal tiene interfaz serie; cuando el videoterminal tiene interfaz paralela, este indicador señala el estado de encendido del videoterminal (véanse apéndices 6 y 7).

**2) Teclas alfabéticas (Алфавитные клавиши).** El teclado con la disposición de las teclas de ambos alfabetos (latino y cirílico) (véase apéndice 7) posee 31 teclas alfabéticas, mientras que el teclado para la disposición del alfabeto latino conforme a la distribución de teclas «QWERTY» (véase apéndice 6) tiene 26 teclas.

El videoterminal transmite el código «UNSHIFT» de estas teclas, salvo en el caso de que se pulse la tecla «SHIFT» o esté pulsada la tecla «LOCK». En este último caso, en la condición «SHIFT» se conservan solo las teclas alfabéticas.

En la tabla 2 se muestran los códigos de 16 bits de las teclas alfabéticas para la disposición del alfabeto latino según la distribución «QWERTY», y en la tabla 3, para la disposición de las letras de ambos alfabetos.

**3) Teclas no alfabéticas (Неалфавитные клавиши).** Así se denominan las teclas que corresponden a números y símbolos. El videoterminal transmite el código «UNSHIFT» de estas teclas, salvo en el caso de que se pulse la tecla «SHIFT». La tecla «LOCK» pulsada no actúa sobre ellas. En la tabla 4 se muestran los códigos de 16 bits de las teclas no alfabéticas para la distribución del alfabeto latino según «QWERTY», y en la tabla 5, para la distribución de ambos alfabetos, latino y cirílico.

**4) Teclas de comando (Клавиши команд).** En el teclado hay teclas que transmiten códigos de comando. Si estos códigos se transmiten al videoterminal procedentes de la computadora (ЭВМ), el videoterminal ejecuta las acciones correspondientes. Estas acciones se describen con más detalle en el subapartado 2.2.1.

En la tabla 6 se muestran los códigos de 16 bits de las teclas de comando y se da una breve descripción de su acción. Las teclas de comando generan los mismos códigos independientemente de las condiciones «UNSHIFT» o «SHIFT» del teclado.

---

## Página 45 (PDF 45) — Página impresa 44

![Escaneo de la página impresa 44](imagenes/Manual_usuario/pagina-045.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 44

*Continuación de §7.1:*

**5) Teclas que transmiten dos códigos (Клавиши, передающие два кода).** En el teclado hay 7 teclas que, al pulsarlas, transmiten a la computadora (ЭВМ) dos códigos. Estas teclas se dividen en dos grupos, situados a ambos lados de la tecla de espacio (пробел): 4 teclas de desplazamiento del cursor (a la derecha), con inscripciones en forma de flechas en 4 direcciones, y 3 teclas (a la izquierda) sin inscripciones.

De los dos códigos transmitidos, el primero es siempre AP2 (`1В`, de 16 bits). Si los códigos transmitidos por las teclas de desplazamiento del cursor llegan al videoterminal desde la computadora (ЭВМ), el cursor se desplaza una posición en la dirección correspondiente; en caso contrario, estas cuatro teclas pueden utilizarse como teclas de funciones definidas por el usuario.

En la tabla 7 se dan los códigos de 16 bits de las teclas de desplazamiento del cursor y en la tabla 8, las teclas funcionales.

**6) Teclas que no transmiten códigos (Клавиши, не передающие коды).** En total hay seis en el teclado. Las teclas «SHIFT» y «LOCK» modifican los códigos transmitidos por otras teclas según el método descrito anteriormente.

A continuación se describe la función de las demás teclas:

- **COPY:** se utiliza para transmitir el contenido de la pantalla al dispositivo de impresión conectado al videoterminal. Su función se realiza localmente; si el dispositivo de impresión no está conectado, esta tecla no tiene efecto.
- **SCR:** se utiliza para solicitar nueva información en la pantalla cuando el videoterminal trabaja en el modo de recepción controlada (HOLD SCREEN MODE).
- **RESET:** cuando se pulsa simultáneamente con la tecla «CTRL», se produce la inicialización general del videoterminal, dejándolo como si acabara de encenderse.
- **CTRL:** se utiliza junto con las teclas alfanuméricas para generar códigos de comando. Si la tecla «CTRL» está pulsada, al pulsar cualquier tecla alfanumérica se ponen a «0» los dos bits más significativos del código transmitido, formándose así un código de 16 bits en el intervalo `00–1F`, es decir, el código de comando. En las tablas 2, 3, 4 y 5 se muestran los códigos transmitidos por las teclas alfanuméricas con la tecla «CTRL» pulsada.

---

## Página 46 (PDF 46) — Página impresa 45

![Escaneo de la página impresa 45](imagenes/Manual_usuario/pagina-046.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 45

### Tabla 2. Códigos de 16 bits de las teclas alfabéticas para la disposición «QWERTY» (Таблица 2. Шестнадцатиразрядные коды алфавитных клавиш для расположения по "QWERTY")

| Tecla (Клавиша) | Código «UNSHIFT» (Код "UNSHIFT") | Código «SHIFT» (Код "SHIFT") | Código con la tecla «CTRL» pulsada (Код с нажатой клавишей "CTRL") |
|---|---|---|---|
| A | 61 | 41 | 01 (SOH) |
| B | 62 | 42 | 02 (STX) |
| C | 63 | 43 | 03 (ETX) |
| D | 64 | 44 | 04 (EOT) |
| E | 65 | 45 | 05 (ENQ) |
| F | 66 | 46 | 06 (ACK) |
| G | 67 | 47 | 07 (BEL)* |
| H | 68 | 48 | 08 (BS)* |
| I | 69 | 49 | 09 (HT)* |
| J | 6A | 4A | 0A (LF)* |
| K | 6B | 4B | 0B (VT) |
| L | 6C | 4C | 0C (FF) |
| M | 6D | 4D | 0D (CR)* |
| N | 6E | 4E | 0E (SO) |
| O | 6F | 4F | 0F (SI) |
| P | 70 | 50 | 10 (DLE)* |
| Q | 71 | 51 | 11 (XON)* |
| R | 72 | 52 | 12 (DC2) |
| S | 73 | 53 | 13 (XOFF)* |
| T | 74 | 54 | 14 (DC4) |
| U | 75 | 55 | 15 (NAK) |
| V | 76 | 56 | 16 (SYN) |
| W | 77 | 57 | 17 (ETB) |
| X | 78 | 58 | 18 (CAN) |
| Y | 79 | 59 | 19 (EM) |
| Z | 7A | 5A | 1A (SUB) |

**Nota (Примечание).** El videoterminal ejecuta los comandos marcados con asterisco (Выполняются видеотерминалом команды, отмеченные звездочкой).

---

## Página 47 (PDF 47) — Página impresa 46

![Escaneo de la página impresa 46](imagenes/Manual_usuario/pagina-047.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 46

### Tabla 3. Códigos de 16 bits de las teclas alfabéticas para la distribución de los alfabetos latino y cirílico (GOST 14289-69) (Таблица 3. Шестнадцатиразрядные коды алфавитных клавиш для распределения алфавитов латинского и кириллицы (ГОСТ 14289-69))

| Tecla (Клавиша) | Código «UNSHIFT» (Код "UNSHIFT") | Código «SHIFT» (Код "SHIFT") | Código con la tecla «CTRL» pulsada (Код с нажатой клавишей "CTRL") |
|---|---|---|---|
| Ю @ | 40 | 60 | 00 (NUL) |
| А A | 41 | 61 | 01 (SOH) |
| Б B | 42 | 62 | 02 (STX) |
| Ц C | 43 | 63 | 03 (ETX) |
| Д D | 44 | 64 | 04 (EOT) |
| Е E | 45 | 65 | 05 (ENQ) |
| Ф F | 46 | 66 | 06 (ACK) |
| Г G | 47 | 67 | 07 (BEL)* |
| Х H | 48 | 68 | 08 (BS)* |
| И I | 49 | 69 | 09 (HT)* |
| Й J | 4A | 6A | 0A (LF)* |
| К K | 4B | 6B | 0B (VT) |
| Л L | 4C | 6C | 0C (FF) |
| М M | 4D | 6D | 0D (CR)* |
| Н N | 4E | 6E | 0E (SO)* |
| О O | 4F | 6F | 0F (SI) |
| П P | 50 | 70 | 10 (DLE)* |
| Я Q | 51 | 71 | 11 (XON)* |
| Р R | 52 | 72 | 12 (DC2) |
| С S | 53 | 73 | 13 (XOFF)* |
| Т T | 54 | 74 | 14 (DC4) |
| У U | 55 | 75 | 15 (NAK) |
| Ж V | 56 | 76 | 16 (SYN) |
| В W | 57 | 77 | 17 (ETB) |
| Ь X | 58 | 78 | 18 (CAN) |
| Ы Y | 59 | 79 | 19 (EM) |
| З Z | 5A | 7A | 1A (SUB) |
| Ш [ | 5B | 7B | 1B (AR2)* |
| Э \ | 5C | 7C | 1C (FS) |
| Щ ] | 5D | 7D | 1D (GS) |
| Ч ^ | 5E | 7E | 1E (RS) |

**Nota (Примечание).** El videoterminal ejecuta los comandos marcados con asterisco (Выполняются видеотерминалом команды, отмеченные звездочкой).

---

## Página 48 (PDF 48) — Página impresa 47

![Escaneo de la página impresa 47](imagenes/Manual_usuario/pagina-048.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 47

### Tabla 4. Códigos de 16 bits de las teclas no alfabéticas para la distribución del alfabeto latino según «QWERTY» (Таблица 4. 16-разрядные коды неалфавитных клавиш для распределения латинского алфавита по "QWERTY")

| Tecla (Клавиша) | Código «UNSHIFT» (Код "UNSHIFT") | Código «SHIFT» (Код "SHIFT") | Código con la tecla «CTRL» pulsada (Код с нажатой клавишей "CTRL") |
|---|---|---|---|
| 0 | 30 | 30 | 10 (DLE)* |
| ! 1 | 31 | 21 | 11 (XON)* |
| " 2 | 32 | 22 | 12 (DC2) |
| # 3 | 33 | 23 | 13 (XOFF)* |
| $ 4 | 34 | 24 | 14 (DC4) |
| % 5 | 35 | 25 | 15 (NAK) |
| & 6 | 36 | 26 | 16 (SYN) |
| ' 7 | 37 | 27 | 17 (ETB) |
| ( 8 | 38 | 28 | 18 (CAN) |
| ) 9 | 39 | 29 | 19 (EM) |
| * : | 3A | 2A | 1A (SUB) |
| + ; | 3B | 2B | 1B (ESC)* |
| < , | 2C | 3C | 1C (FS) |
| = - | 2D | 3D | 1D (GS) |
| > . | 2E | 3E | 1E (RS) |
| ? / | 2F | 3F | 1F (US) |
| @ &#96; | 60 | 40 | 00 (NUL) |
| [ { | 7B | 5B | 1B (AR2)* |
| \ \| | 7C | 5C | 1C (FS) |
| ] } | 7D | 5D | 1D (GS) |
| ^ ~ | 7E | 5E | 1E (RS) |
| `_` | 5F | 5F | 1F (US) |

*Nota:* en la última fila el rótulo de la tecla está degradado en el escaneo (se ve un punto y un guion); por los códigos (`5F`/`5F`) corresponde a `_`. En la fila de `@` y comilla grave (&#96;) el primer glifo está emborronado y el segundo es una comilla alta; los códigos `60`/`40` confirman la lectura. El original no incluye fila para `ESC` en el rótulo de la tecla, aunque el código `1B` aparece asociado a `(ESC)*`.

**Nota (Примечание).** El videoterminal ejecuta los comandos marcados con asterisco (Выполняются видеотерминалом команды, отмеченные звездочкой).

---

## Página 49 (PDF 49) — Página impresa 48

![Escaneo de la página impresa 48](imagenes/Manual_usuario/pagina-049.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 48

### Tabla 5. Códigos de 16 bits de las teclas no alfabéticas (comandos) para la distribución latina y cirílica, GOST 14289-69 (Таблица 5. 16-разрядные коды неалфавитных команд для распределения латинского и кириллицы ГОСТ 14289-69)

| Tecla (Клавиша) | Código «UNSHIFT» (Код "UNSHIFT") | Código «SHIFT» (Код "SHIFT") | Código con la tecla «CTRL» pulsada (Код с нажатой клавишей "CTRL") |
|---|---|---|---|
| 0 | 30 | 30 | 10 (DLE)* |
| 1 ! | 31 | 21 | 11 (XON)* |
| 2 " | 32 | 22 | 12 (DC2) |
| 3 # | 33 | 23 | 13 (XOFF)* |
| 4 $ | 34 | 24 | 14 (DC4) |
| 5 % | 35 | 25 | 15 (NAK) |
| 6 & | 36 | 26 | 16 (SYN) |
| 7 ' | 37 | 27 | 17 (ETB) |
| 8 ( | 38 | 28 | 18 (CAN) |
| 9 ) | 39 | 29 | 19 (EM) |
| : * | 3A | 2A | 1A (SUB) |
| ; + | 3B | 2B | 1B (AR2)* |
| , < | 2C | 3C | 1C (FS) |
| - = | 2D | 3D | 1D (GS) |
| . > | 2E | 3E | 1E (RS) |
| / ? | 2F | 3F | 1F (US) |
| `_` | 5F | 5F | 1F (US) |

*Notas de lectura:* en el encabezado de la tabla el original dice «неалфавитных команд» (probablemente por «неалфавитных клавиш»). El símbolo de la fila `4` aparece como un signo circular degradado (tipo `¤`); por el código `24` corresponde a `$`. En la última fila la columna «UNSHIFT» muestra solo «5» (la `F` está desvaída); por la fila homóloga de la tabla 4 y por la columna «SHIFT» (`5F`) se restituye `5F`.

**Nota (Примечание).** El videoterminal ejecuta los comandos marcados con asterisco (Выполняются видеотерминалом команды, отмеченные звездочкой).

---

## Página 50 (PDF 50) — Página impresa 49

![Escaneo de la página impresa 49](imagenes/Manual_usuario/pagina-050.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 49

*Nota:* el escaneo de esta página está muy desvaído (texto gris claro); las lecturas se han comprobado con ampliación y contraste, y las zonas irrecuperables se indican.

### Tabla 6. Códigos de 16 bits de las teclas de comando (Таблица 6. 16-разрядные коды клавиш команд)

| Tecla (Клавиша) | Código (Код) | Acción que ejecuta el videoterminal al recibir el código (Выполняемое видеотерминалом действие при получении кода) |
|---|---|---|
| ВШ BS | 08 | Retroceso de un paso (Возврат на шаг) |
| `--->\|` | 09 | Tabulación horizontal (Горизонтальная табуляция) |
| `<---'` | 0A | Nueva línea (Новая строка) |
| `\|<---` | 0D | Retorno del cursor (Возврат курсора) |
| AP2 ESC | 1B | Interpreta el siguiente signo recibido como comando (Интерпретирует следующий знак, получаемый в качестве команды) |
| ПРОБЕЛ (espacio) | 20 | Detiene el avance en la pantalla, borrando lo que había antes (Останавливает шаг на экране, стирая то, что имело место ранее) |
| ЗБ DEL | 7F | Ninguna [acción] (Никакого [действия]) |

*Nota:* en la última fila solo se distingue «Никакого»; se reconstruye la palabra «действия» por el contexto. El código de `ЗБ DEL` es `7F` (parcialmente desvaído).

### Tabla 7. Códigos de las teclas de desplazamiento del cursor (Таблица 7. Коды клавиш перемещения курсора)

| Tecla (Клавиша) | Códigos de 16 bits transmitidos (Передаваемые 16-разрядные коды) |
|---|---|
| Стрелка вверх (flecha arriba) | `1B 41` (AP2 A) |
| Стрелка вниз (flecha abajo) | `1B 42` (AP2 B) |
| Стрелка вправо (flecha derecha) | `1B 43` (AP2 C) |
| Стрелка влево (flecha izquierda) | `1B 44` (AP2 D) |

### Tabla 8. Códigos de las teclas funcionales (Таблица 8. Коды функциональных клавиш)

| Tecla (Клавиша) | Códigos de 16 bits transmitidos (Передаваемые 16-разрядные коды) |
|---|---|
| Белая левая (tecla blanca izquierda) | `1B 50` (AP2 P) |
| Белая средняя (tecla blanca central) | `1B 51` (AP2 Q) |
| Белая правая (tecla blanca derecha) | `1B 52` (AP2 R) |

*Nota de lectura (tablas 7 y 8):* los códigos de estas dos tablas están muy desvaídos en el escaneo; su lectura (`1B 41`–`1B 44` y `1B 50`–`1B 52`, con las letras AP2 `A`–`D` y `P`–`R`) se confirma por la serie `1B` + código del signo y por el orden de las teclas.

---

## Página 51 (PDF 51) — Página impresa 50

![Escaneo de la página impresa 50](imagenes/Manual_usuario/pagina-051.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 50

### 7.2. Trabajo en modo computadora (Работа в режиме ЭВМ)

Si la tecla «LOCK» está libre, al pulsar cualquier tecla alfanumérica se genera el código correspondiente a las letras mayúsculas del cirílico o a las minúsculas del alfabeto latino, así como a los números o signos.

- Para generar los códigos de las letras mayúsculas del alfabeto latino o de las minúsculas del cirílico, números o signos de la parte superior de la inscripción en la tecla, es necesario que la tecla «SHIFT» esté pulsada.
- Si la tecla «LOCK» está pulsada, se generan las letras mayúsculas del alfabeto latino o las minúsculas del cirílico; dicha tecla no afecta a las teclas no alfabéticas.
- Cuando se ha seleccionado el juego combinado de signos (véase apéndice 8), las teclas «SHIFT» y «LOCK» cambian el alfabeto latino por el cirílico (letras mayúsculas). Si las teclas «SHIFT» y «LOCK» están libres, entonces quedan seleccionadas las letras del cirílico.
- Para generar los códigos de comando indicados en las columnas 0 y 1 de las tablas de los apéndices 1, 2 y 3, es necesario pulsar simultáneamente la tecla «CTRL» y la tecla correspondiente a las columnas 5 y 4 de esas tablas. No obstante, para algunos comandos están destinadas teclas especiales (`BS`, `HT`, `LF`, `CR` y `AP2`).

### 7.3. Trabajo en modo impresión (Работа в режиме печати)

- Conectar el dispositivo de impresión al conector correspondiente en el panel trasero del videoterminal, utilizando para ello un cable cuya longitud no supere 15 m (véase apéndice 19, elemento 7).
- Imprimir el texto que se encuentra en la pantalla.
- Pulsar la tecla `COPY`; el producto pasa al modo de impresión, estableciendo la comunicación en una sola dirección desde el videoterminal hacia el dispositivo de impresión. Se realiza la impresión de todo el contenido de la pantalla.

### 8. Montaje del videoterminal (Монтаж видеотерминала)

Para el montaje del videoterminal no es necesario ensamblar sus partes constitutivas (teclado, bloque lógico y monitor). Solo es necesario instalarlo sobre la superficie de trabajo del lugar previsto para su explotación.

**8.1.** Desde el lugar de producción hasta el emplazamiento de montaje, el videoterminal se transporta en su embalaje.

---

## Página 52 (PDF 52) — Página impresa 51

![Escaneo de la página impresa 51](imagenes/Manual_usuario/pagina-052.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 51

*Continuación de §8:*

**8.2.** Al desembalar el videoterminal deben efectuarse las operaciones siguientes:

1) Retirar la tapa de la caja en la que está embalado el videoterminal.
2) Extraer las partes que constituyen el videoterminal (el teclado, el bloque lógico y el monitor), así como el juego de repuestos y herramientas (ЗИП) y la documentación de uso.
3) Retirar el embalaje (bolsa de nailon) de las partes correspondientes, evitando dañar las bolsas.
4) Comprobar el conjunto de suministro conforme a la sección 3.
5) Realizar una inspección exterior del videoterminal, retirando cualquier objeto que le sea extraño.

**8.3.** Preparar el cable de conexión con la computadora (ЭВМ) según el tipo de interfaz (IRPR, IRPS o C2) que se vaya a utilizar, conforme a los apéndices 8 y 9. La misma operación debe realizarse con el cable de conexión del dispositivo de impresión conforme al apéndice 10. Para llevar a cabo este trabajo se puede emplear el juego de repuestos y herramientas (ЗИП).

**8.4.** Instalar el videoterminal en el lugar destinado especialmente para él. Al emplazamiento de montaje no se le imponen requisitos especiales; para instalar el videoterminal solo se necesita una mesa situada en un local que cumpla las condiciones de explotación del videoterminal.

**8.5.** Conectar el teclado al conector destinado a tal fin del bloque lógico `CID 7205.M1 BL`.

Para ello es necesario retirar el panel frontal del videoterminal, conectar el conector y, a continuación, volver a colocar el panel en su sitio.

El cable situado en el panel trasero del dispositivo y destinado a su conexión a la línea debe conectarse a una toma tripolar con puesta a tierra.

**8.6.** Conectar el mazo de interconexión del bloque lógico al monitor conforme a la posición 3 del apéndice 19.

**8.7.** Queda prohibido conectar a la red de alimentación del videoterminal motores eléctricos, equipos de soldadura u otros dispositivos que generen ruidos potentes.

**8.8.** Para una explotación adecuada, el videoterminal debe instalarse en un local cuyas condiciones climáticas satisfagan los requisitos de funcionamiento del producto.

---

## Página 53 (PDF 53) — Página impresa 52

![Escaneo de la página impresa 52](imagenes/Manual_usuario/pagina-053.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 52

**8.9. Condiciones climáticas (Климатические условия).**

1) Límites de trabajo (Предельные рабочие):

| Parámetro | Valor |
|---|---|
| Temperatura ambiente | de 5 a 40 °C (278–313 K) |
| Humedad relativa | del 40 al 90 % a 30 °C (303 K) |
| Presión atmosférica | de 84 a 107 kPa |

2) Condiciones normales de servicio (Нормальные эксплуатационные):

| Parámetro | Valor |
|---|---|
| Temperatura ambiente | (20 ± 5) °C |
| Humedad relativa | (60 ± 15) % |
| Presión atmosférica | 84–107 kPa |

**8.10.** El videoterminal funciona normalmente en condiciones de vibración a una frecuencia de hasta 25 Hz y una amplitud no superior a 0,1 mm.

**8.11.** El videoterminal conserva su capacidad de trabajo durante variaciones suaves y bruscas de la tensión de la red de alimentación de (220 +22/−33) V.

### 9. Arranque del videoterminal (Пуск видеотерминала)

**9.1.** Para el arranque se necesitan el conector del bucle cerrado (tapón, заглушка), según el tipo de interfaz, y el soporte de los programas de prueba.

**9.2.** El conector del bucle cerrado se acopla al conector de conexión con la computadora (ЭВМ) (véase apéndice 19, elemento 8) y se conecta el conector de alimentación del videoterminal (véase apéndice 19, elemento 3) a la red de 220 V (50 o 60 Hz).

**9.3.** Se enciende el dispositivo. Si el potenciómetro de brillo no está en la posición mínima (brillo nulo), en menos de 30 s debe aparecer el cursor en la esquina superior izquierda de la pantalla. La pantalla está completamente limpia de caracteres.

Si en el teclado del videoterminal se ilumina el indicador «связь» (enlace), ello indica que el videoterminal está listo para continuar el arranque.

Si esto no ocurre, es necesario inicializar el videoterminal pulsando simultáneamente las teclas «CTRL» y «RESET»; en la pantalla debe aparecer el videopatrón (видеопатрон).

Si no ocurre lo expuesto anteriormente, se cancela el arranque y se procede a la reparación del producto.

**9.4.** Al pulsar distintos signos y comandos para comprobar el modo alfanumérico, debe observarse en la pantalla su estructura y ejecución correctas.

Si se detecta cualquier defecto en los signos o en la ejecución de los comandos, se cancela el arranque y se repara el videoterminal.

---

## Página 54 (PDF 54) — Página impresa 53

![Escaneo de la página impresa 53](imagenes/Manual_usuario/pagina-054.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 53

*Continuación de §9:*

**9.5.** Para comprobar el modo gráfico es necesario realizar lo siguiente:

- Para entrar en el modo gráfico, pulsar simultáneamente las teclas «УС» y «Р» (CTRL y P).
- Se permite visualizar la imagen gráfica en la pantalla pulsando la tecla «ПРОБЕЛ» (SP).
- Pulsar simultáneamente las teclas СПС 2 (SHIFT 2) para borrar el contenido de la pantalla, con lo que se realiza la limpieza de la memoria de refresco del bloque gráfico.
- Pulsar simultáneamente las teclas СПС 3 (SHIFT 3) para la imagen inversa; en la pantalla debe aparecer un raster iluminado de la imagen gráfica sobre fondo oscuro, mediante el cual se determinan las zonas de la imagen gráfica.
- Pulsar simultáneamente las teclas СПС 4 (SHIFT 4); en un lugar arbitrario de la pantalla debe aparecer el cursor gráfico en forma de cruz parpadeante. Si se pulsan simultáneamente las teclas СПС 5 (SHIFT 5), el cursor desaparece.
- Para encender un punto, pulsar simultáneamente las teclas СПС 6 (SHIFT6). El punto aparecerá en la posición del cursor o en el valor de coordenadas actual.
- En las condiciones indicadas, realizar desplazamientos por los ejes de coordenadas en las 8 direcciones posibles (véase apéndice 15).
- Se puede borrar el contenido de la pantalla pulsando la tecla СПС 2 (SHIFT 2), con lo que la zona gráfica de la imagen se limpia completamente de rasters.
- Para salir del modo gráfico es necesario pulsar simultáneamente las teclas «УС» y J (НС o LF).

**9.6.** Si se detecta cualquier defecto en la ejecución de los comandos del punto 9.5, se cancela el arranque y se repara el videoterminal.

**9.7.** Si el videoterminal trabaja con un dispositivo de impresión, se apaga el videoterminal y se acopla el conector del cable de interconexión con el dispositivo de impresión al conector correspondiente del videoterminal. (Apéndice 19, elemento 7).

---

## Página 55 (PDF 55) — Página impresa 54

![Escaneo de la página impresa 54](imagenes/Manual_usuario/pagina-055.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 54

*Continuación de §9 (punto 9.7):*

A continuación se enciende el videoterminal y se establece en las condiciones de trabajo con el teclado (véase el punto 9.3). Después de ello se escribe el texto en la pantalla, se ajusta el dispositivo de impresión al modo «Линия» (Línea) y se pulsa la tecla «Пч» (COPY); como resultado, el texto presentado en la pantalla debe ser impreso por el dispositivo de impresión. Si esto no ocurre, es necesario comprobar el acoplamiento y la fijación de los conectores del cable de interconexión, tanto en el panel del videoterminal como en el dispositivo de impresión, así como la posición del papel en el dispositivo de impresión en su modo de funcionamiento («Линия»). Una vez realizadas todas estas operaciones y aseguradas las condiciones necesarias, se pulsa de nuevo la tecla «Пч» (COPY), lo que debe provocar la impresión del texto escrito en la pantalla.

Si no se realiza la impresión, se desconecta el videoterminal de la red de alimentación y se comprueban los puentes ХА 2, ХА 3 y ХА 4 en el bloque lógico `CID 7205.M1 BL`, que deben estar conectados de acuerdo con el dispositivo de impresión conectado (véase el apéndice 13). A continuación se vuelve a conectar el videoterminal a la red y se repite el proceso descrito. Si tras realizar todo lo anterior no se efectúa la impresión, se cancela el arranque y se repara el videoterminal.

**9.8.** Se apaga el videoterminal, se desconecta el conector del bucle cerrado y se conecta con el cable de interconexión con el sistema de cómputo (СМ3, СМ4 o sus análogos). Se enciende el videoterminal. Se carga el programa de prueba en la memoria operativa (оперативная память) de la computadora (ЭВМ), como se indica en el documento «Descripción de uso» (Описание применения), y se comprueba el funcionamiento del videoterminal según la metodología de dicho documento. Si se detecta alguna anomalía durante la ejecución de una subrutina determinada, esta última puede repetirse indefinidamente con el fin de evaluar adecuadamente el fallo detectado y adoptar la decisión correspondiente.

### 10. Puesta en servicio del videoterminal montado (Сдача в эксплуатацию смонтированного видеотерминала)

**10.1.** Una vez finalizado con éxito el arranque del videoterminal, el usuario anota sus conclusiones sobre el estado del videoterminal y su disposición para la explotación en el Acta de recepción (Справка о приеме) (véase el punto 18), confirmándolas con su firma y sello.

**10.2.** El videoterminal puede someterse a pruebas de recepción y entrega (приемо-сдаточные испытания) a solicitud del НОТО del usuario, de conformidad con las ТУП.

**10.3.** El programa y los métodos de las pruebas de recepción y entrega se dan en el apéndice 20.

**10.4.** Las pruebas de recepción y entrega se realizan en condiciones climáticas normales de explotación; véase la sección 8.10 [sic] del presente Manual de uso.

**10.5.** Los medios auxiliares (вспомогательные средства) necesarios para realizar las pruebas de recepción y entrega son proporcionados por el cliente.

---

## Página 56 (PDF 56) — Página impresa 55

![Escaneo de la página impresa 55](imagenes/Manual_usuario/pagina-056.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 55

*Continuación de §10:*

**10.6.** Si se detecta alguna discrepancia del videoterminal durante las pruebas de recepción y entrega, este último se detiene y se presenta la reclamación (рекламация) correspondiente al НОТО, al proveedor correspondiente.

### 11. Condiciones de almacenamiento y transporte (Условия хранения и транспортировки)

#### 11.1. Almacenamiento (Хранение)

**11.1.1.** El producto debe almacenarse en el embalaje original del fabricante.

**11.1.2.** El producto debe almacenarse en estanterías, en locales con una temperatura de 5 °C a 35 °C y una humedad relativa no superior al 85 %.

**11.1.3.** No se permite almacenar los productos en locales junto con líquidos, ácidos y otros productos que provoquen corrosión.

**11.1.4.** Después de un almacenamiento prolongado (más de 30 días), no se debe conectar el videoterminal a la red inmediatamente después de desembalarlo. Es necesario mantenerlo desembalado durante 6 horas antes de conectarlo.

#### 11.2. Transporte (Транспортировки)

#### 11.2.1. Condiciones de transporte (Условия транспортировки)

- Temperatura — de −50 a +50 °C (de 223 K a 323 K).
- Humedad relativa, con el producto embalado — hasta 95 % a 30 °C.
- Vibración de transporte con una aceleración de 30 m/s² (en el original: `30 м/кв.сек`) — de 80 a 120 golpes/min.
- Presión atmosférica — de 84 a 107 kPa.

### 12. Mantenimiento técnico (Техническое обслуживание)

**12.1.** El mantenimiento técnico tiene, en lo fundamental, carácter preventivo (предварительный характер) y se realiza en el lugar de explotación del videoterminal.

**12.2.** Para el videoterminal se han establecido los siguientes tipos de mantenimiento técnico:

---

## Página 57 (PDF 57) — Página impresa 56

![Escaneo de la página impresa 56](imagenes/Manual_usuario/pagina-057.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 56

*Continuación de §12:*

#### 12.2.1. Mantenimiento diario (Ежедневное обслуживание)

Para el mantenimiento diario se prevén los siguientes trabajos: limpieza con un trozo de tela seca de las superficies del videoterminal, incluida la pantalla, con el fin de eliminar el polvo que se deposita en ella. Además de esto, se realiza una inspección exterior (внешний осмотр) del videoterminal (véase la sección 12.7.1).

#### 12.2.2. Mantenimiento cada seis meses (Обслуживание каждые шесть месяцев)

Para el mantenimiento técnico cada 6 meses se prevén los siguientes trabajos:

- Medición de los valores de tensión que llegan a los bloques de elementos (элементные блоки) (véase la sección 12.7.2).
- Limpieza de los contactos de los distintos conectores, con comprobación simultánea del estado de los diversos elementos de fijación e interconexión, incluidos los conectores del videoterminal destinados a su enlace con la computadora (ЭВМ) y con el dispositivo de impresión.
- Comprobación del funcionamiento del videoterminal mediante la ejecución de una tarea de control (контрольная задача) según la metodología descrita en el documento «Descripción de uso» (Описание применения).

**12.3.** Para realizar los trabajos de mantenimiento diario no se requiere personal especialmente preparado en mantenimiento técnico, es decir, estos tipos de mantenimiento pueden ser realizados por el operador del videoterminal u otras personas designadas para realizar estos trabajos.

Para realizar los trabajos de mantenimiento semestral se requiere personal de mantenimiento técnico especialmente instruido para llevar a cabo los trabajos de mantenimiento de este videoterminal.

**12.4.** Para llevar a cabo todos los tipos de trabajos de mantenimiento no se requieren locales ni puestos de trabajo especiales, es decir, los trabajos de mantenimiento se realizan en el lugar de explotación del videoterminal.

**12.5.** Para realizar el mantenimiento técnico con una periodicidad de 1 vez cada 6 meses es necesario disponer de un soporte del programa de prueba (носитель тестовой программы) (tarea de control) y de la «Descripción de uso de los programas de prueba» (Описание применения тестовых программ).

**12.6.** En la tabla del apéndice 23 se da una breve descripción de los distintos tipos de mantenimiento técnico preventivo planificado (предварительное планируемое техническое обслуживание), donde se indica la periodicidad y los medios necesarios para su realización.

---

## Página 58 (PDF 58) — Página impresa 57

![Escaneo de la página impresa 57](imagenes/Manual_usuario/pagina-058.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 57

*Continuación de §12:*

#### 12.7. Metodología para el mantenimiento técnico (Методика для технического обслуживания)

**12.7.1.** En la inspección exterior (внешний осмотр) del videoterminal se comprueba la fijación correcta de los cables de conexión del monitor (cable de vídeo y de alimentación), así como el cable de enlace con el sistema de cómputo y con el dispositivo de impresión. Además, se comprueba la fijación de los tornillos de la carcasa del videoterminal. Todas las partes exteriores del videoterminal, incluida la pantalla del monitor, el teclado y el bloque lógico, se limpian con un trozo seco de tela suave.

**12.7.2.** Para realizar el mantenimiento semestral es necesario desmontar el videoterminal observando la siguiente secuencia:

- Retirar el panel frontal; desconectar el cable de enlace con el teclado.
- Desconectar los cables de enlace entre el videoterminal y el sistema de cómputo, así como el cable de enlace del videoterminal con el dispositivo de impresión.
- Desconectar los mazos de enlace del bloque lógico con el monitor.
- Retirar los tornillos de fijación del chasis del bloque lógico con cubierta de plástico (пластмассовое покрытие).
- Retirar la cubierta de plástico.
- Extraer los bloques de elementos (bloques lógico y gráfico).
- Desconectar el mazo de alimentación (жгут питания) de los bloques de elementos.

**12.7.3.** Los contactos del conector del teclado se limpian con cualquier material abrasivo que elimine la capa oscura que cubre los contactos, o bien con una goma de borrar de tinta y otros medios similares. Además, se limpian con un trozo de tela seca el bloque de elementos y la parte interior del bastidor, y es necesario comprobar que los componentes situados en la base estén bien fijados. Se limpia la superficie del teclado.

**12.7.4.** El montaje del videoterminal se realiza en el orden siguiente (véanse los apéndices 24 y 25):

1) En el bastidor se colocan sus mazos internos: el mazo 3 (variante serie) o el mazo 7 (variante paralela), que unen los bloques de elementos con la fuente y con los conectores de vídeo, del dispositivo de impresión y de la computadora (ЭВМ).
2) Comprobar la fijación correcta de los mazos indicados anteriormente y de los tornillos regulables de los conectores.
3) Instalar el bloque lógico de elementos `CID 7205.M1 BL` (serie o paralelo, según la variante) y fijarlo bien.

---

## Página 59 (PDF 59) — Página impresa 58

![Escaneo de la página impresa 58](imagenes/Manual_usuario/pagina-059.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 58

*Continuación de §12.7.4:*

4) Instalar el bloque gráfico y comprobar que esté bien fijado.
5) Instalar el chasis dentro de la cubierta de plástico del bloque lógico.
6) Fijar el teclado del videoterminal al bloque lógico de elementos `CID 7205.M1 BL`.
7) Instalar el panel frontal del bloque lógico.
8) Instalar el monitor sobre el bloque lógico.
9) Realizar las conexiones del monitor con el bloque lógico mediante los mazos 4 y 5.
10) Conectar el cable de enlace con el dispositivo de impresión.
11) Conectar el cable de interfaz con la computadora (ЭВМ).
12) Conectar el conector de alimentación.

**12.7.5.** La comprobación del funcionamiento correcto del videoterminal se realiza mediante el programa de prueba cuando no hay fallos (при отсутствии сбоев). Para la ejecución de este programa, véase «Descripción de uso» (Описание применения).

### 13. Marcado y embalaje (Маркировка и упаковка)

**13.1.** El marcado del producto debe contener los datos siguientes:

- código del videoterminal (шифр видеотерминала);
- marca comercial de la empresa fabricante (товарный знак предприятия-изготовителя);
- número de serie (серийный номер);
- año y mes de fabricación (год и месяц изготовления);
- indicación del país fabricante (указание страны-изготовителя).

**13.2.** El embalaje (упаковочная тара) es una caja de cartón que garantiza una protección fiable del videoterminal frente a los impactos y los factores climáticos durante el transporte y el almacenamiento. Dicho embalaje permite el reembalaje y la reconservación (переупаковка и переконсервация).

El conjunto suministrado dentro del embalaje (véase la sección 3) dispone de embalaje protector individual. El videoterminal está colocado en una bolsa sellada de polietileno; el conjunto de documentación de uso también está sellado en otra bolsa igual y en una tercera bolsa de polietileno se encuentra el juego de repuestos y herramientas (ЗИП).

Todo el conjunto suministrado se amortigua con espuma de poliestireno (пенопласт) u otro medio.

**13.3.** La información sobre el embalaje del videoterminal se da en el apéndice 18, «Certificado de embalaje del videoterminal» (Справка об упаковке видеотерминала).

**13.4.** La masa del producto junto con el embalaje no supera los 28 kg.

---

## Página 60 (PDF 60) — Página impresa 59

![Escaneo de la página impresa 59](imagenes/Manual_usuario/pagina-060.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 59

### 14. Datos sobre el almacenamiento (Сведения о хранении)

*Formulario de registro (en blanco):*

| Fecha (Дата) | Condiciones de almacenamiento (Условия хранения) | Apellido, firma y cargo del responsable del almacenamiento (Фамилия, подпись и должность ответственного за хранение) |
|---|---|---|
| Almacenamiento (хранение) |  |  |
| Salida del almacén (выход со склада) |  |  |

---

## Página 61 (PDF 61) — Página impresa 60

![Escaneo de la página impresa 60](imagenes/Manual_usuario/pagina-061.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 60

### 15. Registro del funcionamiento del videoterminal (Учет работы видеотерминала)

El control del tiempo de funcionamiento (время работы) del videoterminal se registra en dos formularios (справках).

#### 15.1. Registro del tiempo de funcionamiento por horas (Учет работы по часам)

Este formulario (справка) es cumplimentado por la empresa fabricante (предприятие-изготовитель).

| Fecha (Дата) | Objeto de arranque (Объект запуска) | Fuente de alimentación (Источник питания) | Hora de encendido (arranque) (Время включения (запуск)) | Hora de apagado (parada) (Время выключения (останов)) | Tiempo de funcionamiento (Время работы) |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

---

## Página 62 (PDF 62) — Página impresa 61

![Escaneo de la página impresa 61](imagenes/Manual_usuario/pagina-062.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 61

#### 15.2. Datos generales del registro de funcionamiento del videoterminal (Общие данные по учету работы видеотерминала)

Este formulario (справка) se cumplimenta durante la explotación del videoterminal.

*Formulario original (dos bloques de año «19__» lado a lado):*

| Mes (месяц) | Año 19__ (год): cantidad de horas (кол-во часов) | Año 19__ (год): total desde el inicio (всего с начала работы) | Año 19__ (год): firma (подпись) | Año 19__ (год): cantidad de horas (кол-во часов) | Año 19__ (год): total desde el inicio (всего с начала работы) | Año 19__ (год): firma (подпись) |
|---|---|---|---|---|---|---|
| Enero (Январь) |  |  |  |  |  |  |
| Febrero (Февраль) |  |  |  |  |  |  |
| Marzo (Март) |  |  |  |  |  |  |
| Abril (Апрель) |  |  |  |  |  |  |
| Mayo (Май) |  |  |  |  |  |  |
| Junio (Июнь) |  |  |  |  |  |  |
| Julio (Июль) |  |  |  |  |  |  |
| Agosto (Август) |  |  |  |  |  |  |
| Septiembre (Сентябрь) |  |  |  |  |  |  |
| Octubre (Октябрь) |  |  |  |  |  |  |
| Noviembre (Ноябрь) |  |  |  |  |  |  |
| Diciembre (Декабрь) |  |  |  |  |  |  |

---

## Página 63 (PDF 63) — Página impresa 62

![Escaneo de la página impresa 62](imagenes/Manual_usuario/pagina-063.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 62

### 16. Datos sobre la reparación del videoterminal (Сведения о ремонте видеотерминала)

Esta información se tendrá en cuenta en dos formularios (справках), que serán cumplimentados por la organización de mantenimiento técnico (организация техобслуживания, НОТО) durante el plazo de garantía.

#### 16.1. Datos sobre la reparación (Сведения о ремонте)

*Formulario (en blanco):*

| Denominación y código de los componentes del videoterminal (Наименование и шифр составных частей видеотерминала) | Motivo de la entrega a reparación (Обоснование для сдачи в ремонт) | Fecha de entrada (Дата: Вход) | Fecha de salida (Дата: Выход) | Denominación de la empresa de reparación (Наименование ремонтного предприятия) | Número de horas antes de la reparación (Кол-во часов до ремонта) | Tipo de reparación (general, medio) (Тип ремонта (генеральный, средний)) | Denominación de los trabajos de reparación (Наименование ремонтных работ) | Apellido, firma y cargo del responsable (Фамилия, подпись и должность ответственного) |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |

---

## Página 64 (PDF 64) — Página impresa 63

![Escaneo de la página impresa 63](imagenes/Manual_usuario/pagina-064.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 63

#### 16.2. Datos sobre el estado técnico (Сведения о техническом состоянии)

*Formulario (en blanco):*

| Fecha (Дата) | Objeto de la comprobación (Объект проверки) | Estado técnico en el momento actual (Техническое состояние в текущий момент) | Apellido, firma y cargo del responsable (Фамилия, подпись и должность ответственного лица) | Observaciones (Примечания) |
|---|---|---|---|---|
|  |  |  |  |  |

---

## Página 65 (PDF 65) — Página impresa 64

![Escaneo de la página impresa 64](imagenes/Manual_usuario/pagina-065.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 64

### 17. Registro del mantenimiento técnico (Учет технического обслуживания)

Este formulario (справка) será cumplimentado por el НОТО durante el plazo de garantía.

*Formulario (en blanco):*

| Fecha (Дата) | Tipo de mantenimiento técnico (Тип технического обслуживания) | Observaciones sobre el estado técnico (Примечания о техническом состоянии) | Apellido, firma y cargo del responsable (Фамилия, подпись и должность ответственного лица) | Nota (Прим.) |
|---|---|---|---|---|
|  |  |  |  |  |

---

## Página 66 (PDF 66) — Página impresa 65

![Escaneo de la página impresa 65](imagenes/Manual_usuario/pagina-066.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 65

### 18. Certificado de recepción del videoterminal (Свидетельство о приемке видеотерминала)

Videoterminal alfanumérico SM 7213.01 (Алфавитно-цифровой видеотерминал СМ 7213.01)

- **Número de serie (Серийный номер):** `91280` *(manuscrito)*

Corresponde a las condiciones técnicas (Технические условия) para los suministros de exportación `CID 7205.M1-00-00-00-00-ТУП` y se reconoce apto para su explotación (признано годным к эксплуатации).

- **Día, mes y año de envío (День, месяц и год отправки):** `30/6/5` *(manuscrito; lectura dudosa)*
- **Sello (Печать):** [en blanco] · **Firma del responsable del control de calidad (Подпись ответственного за контроль качества):** [rúbrica manuscrita]

**Nota (Примечание).** Este formulario (бланк) es cumplimentado por la empresa fabricante (предприятие-изготовитель) del videoterminal.

---

## Página 67 (PDF 67) — Página impresa 66

![Escaneo de la página impresa 66](imagenes/Manual_usuario/pagina-067.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 66

### 19. Garantía (Гарантийное обязательство)

**19.1.** La empresa fabricante (предприятие-изготовитель) garantiza la conformidad del videoterminal alfanumérico con modo gráfico (СМ 7213.01) con las condiciones técnicas (Техническим условиям) para el suministro de exportación `CID 7205.M1-00-00-00-00 ТУП` solo en caso de que se cumplan las condiciones de explotación, transporte y almacenamiento (складирования) establecidas por las Condiciones Técnicas para los suministros de exportación (Техническими Условиями на экспортные поставки).

**19.2.** El plazo de garantía (Гарантийный срок) del videoterminal suministrado se establece en 12 meses tras la puesta en servicio (после введения в эксплуатацию) y no más de 17 meses desde la fecha de suministro (с даты поставки).

El videoterminal deberá ser sustituido o reparado (sin gastos adicionales) por la empresa fabricante si se detecta cualquier disconformidad con los requisitos de las Condiciones Técnicas de los suministros de exportación `CID 7205.M1-00-00-00-00 ТУП` durante el plazo de garantía (в течении [sic] гарантийного срока).

**19.3.** La empresa fabricante se reserva el derecho de introducir (sin previo aviso) modificaciones en el videoterminal que no vulneren su conformidad con las Condiciones Técnicas para los suministros de exportación `CID 7205.M1-00-00-00-00 ТУП`.

*Nota:* el original termina el apartado 19.3 sin punto final; el texto no continúa en la página siguiente (PDF 68 inicia el apéndice 1).

---

## Página 68 (PDF 68) — Página impresa 67

![Escaneo de la página impresa 67](imagenes/Manual_usuario/pagina-068.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 67

### Apéndice 1. Tabla del código KOI-7, juego 0 (ПРИЛОЖЕНИЕ 1. ТАБЛИЦА КОДА КОИ-7 НАБОР 0 (КОИ-7 Н0))

*Columnas: semicomponente alto del código (00–07); filas: semicomponente bajo (0–F). Las celdas vacías no tienen carácter asignado.*

| | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
|---|---|---|---|---|---|---|---|---|
| 0 |  | SGM | SP | 0 | @ | P | &#96; | p |
| 1 |  | XON | ! | 1 | A | Q | a | q |
| 2 |  |  | " | 2 | B | R | b | r |
| 3 |  | XOFF | # | 3 | C | S | c | s |
| 4 |  |  | ¤ | 4 | D | T | d | t |
| 5 |  |  | % | 5 | E | U | e | u |
| 6 |  |  | & | 6 | F | V | f | v |
| 7 | BEL |  | ' | 7 | G | W | g | w |
| 8 | BS |  | ( | 8 | H | X | h | x |
| 9 | HT |  | ) | 9 | I | Y | i | y |
| A | LF/RGM |  | * | : | J | Z | j | z |
| B |  | ESC | + | ; | K | [ | k | { |
| C |  |  | , | < | L | \ | l | \| |
| D | CR |  | _ | = | M | ] | m | } |
| E |  |  | . | > | N | ^ | n | ~ |
| F |  |  | / | ? | O | - | o | DEL |

*Nota de transcripción:* en el original, la posición `2D` (fila D, columna 02) muestra un trazo bajo (guion bajo `_`) y la `5F` (fila F, columna 05) un trazo centrado (guion `-`); se conserva lo impreso. La posición `24` muestra el signo monetario `¤`; la `60` una comilla grave (&#96;); la `7C` una barra vertical (`\|`).

---

## Página 69 (PDF 69) — Página impresa 68

![Escaneo de la página impresa 68](imagenes/Manual_usuario/pagina-069.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 68

### Apéndice 2. Tabla del código KOI-7, juego 1 (ПРИЛОЖЕНИЕ 2. ТАБЛИЦА КОДА КОИ-7 НАБОР 1 (КОИ-7 Н1))

*Columnas: semicomponente alto del código (00–07); filas: semicomponente bajo (0–F). Las celdas vacías no tienen carácter asignado.*

| | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
|---|---|---|---|---|---|---|---|---|
| 0 |  | SGM | SP | 0 | ю | п | Ю | П |
| 1 |  | XON | ! | 1 | а | я | А | Я |
| 2 |  |  | " | 2 | б | р | Б | Р |
| 3 |  | XOFF | # | 3 | ц | с | Ц | С |
| 4 |  |  | ¤ | 4 | д | т | Д | Т |
| 5 |  |  | % | 5 | е | у | Е | У |
| 6 |  |  | & | 6 | ф | ж | Ф | Ж |
| 7 | BEL. |  | ' | 7 | г | в | Г | В |
| 8 | BS |  | ( | 8 | х | ь | Х | Ь |
| 9 | HT |  | ) | 9 | и | ы | И | Ы |
| A | LF/RGM |  | * | : | й | з | Й | З |
| B |  | ESC | + | ; | к | ш | К | Ш |
| C |  |  | , | < | л | э | Л | Э |
| D | CR |  | _ | = | м | щ | М | Щ |
| E |  |  | . | > | н | ч | Н | Ч |
| F |  |  | / | ? | о | - | О | DEL |

*Nota de transcripción:* como en el apéndice 1, la posición `2D` presenta un trazo bajo (`_`) y la `5F` un trazo centrado (`-`). En la fila 7, columna 00, el original imprime `BEL.` con punto (en el apéndice 1 figura `BEL` sin punto). No aparecen las letras `ъ`/`Ъ` ni `ё`/`Ё`.

---

## Página 70 (PDF 70) — Página impresa 69

![Escaneo de la página impresa 69](imagenes/Manual_usuario/pagina-070.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 69

### Apéndice 3. Tabla del código KOI-7, juego 2 (ПРИЛОЖЕНИЕ 3. ТАБЛИЦА КОДА КОИ-7 НАБОР 2 (КОИ-7 Н2))

*Columnas: semicomponente alto del código (00–07); filas: semicomponente bajo (0–F). Las celdas vacías no tienen carácter asignado. En este juego, las columnas 04–05 contienen mayúsculas latinas y signos, y las columnas 06–07 mayúsculas cirílicas (sin minúsculas cirílicas).*

| | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
|---|---|---|---|---|---|---|---|---|
| 0 |  | SGM | SP | 0 | @ | P | Ю | П |
| 1 |  | XON | ! | 1 | A | Q | А | Я |
| 2 |  |  | " | 2 | B | R | Б | Р |
| 3 |  | XOFF | # | 3 | C | S | Ц | С |
| 4 |  |  | ¤ | 4 | D | T | Д | Т |
| 5 |  |  | % | 5 | E | U | Е | У |
| 6 |  |  | & | 6 | F | V | Ф | Ж |
| 7 | BEL |  | ' | 7 | G | W | Г | В |
| 8 | BS |  | ( | 8 | H | X | Х | Ь |
| 9 | HT |  | ) | 9 | I | Y | И | Ы |
| A | LF/RGM |  | * | : | J | Z | Й | З |
| B |  | ESC | + | ; | K | [ | К | Ш |
| C |  |  | , | < | L | \ | Л | Э |
| D | CR |  | _ | = | M | ] | М | Щ |
| E |  |  | . | > | N | ^ | Н | Ч |
| F |  |  | / | ? | O | - | О | DEL |

*Nota de transcripción:* como en los apéndices 1 y 2, la posición `2D` muestra un trazo bajo (`_`) y la `5F` un trazo centrado (`-`), conservados tal como se imprimen. La `40` (@) está degradada y parece una `e`; se restituye por el juego KOI-7 N2. La `56` (Ф) y la `5A` (Ж) aparecen algo deformadas; la `6A` parece `И`, pero por el juego N2 corresponde a `Й` (la breve no se distingue). La `7C` (Э) y la `7F` (DEL) se leen con claridad.

---

## Página 71 (PDF 71) — Página impresa 70

![Escaneo de la página impresa 70](imagenes/Manual_usuario/pagina-071.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 70

### Apéndice 4. Breve descripción de la secuencia AP-2 (ESC) (ПРИЛОЖЕНИЕ 4. КРАТКОЕ ОПИСАНИЕ ПОСЛЕДОВАТЕЛЬНОСТИ АР-2 (ESC))

**1. Desplazamiento del cursor (Перемещение курсора)**

- `ESC A` — Cursor arriba (Курсор вверх)
- `ESC B` — Cursor abajo (Курсор вниз)
- `ESC C` — Cursor a la derecha (Курсор вправо)
- `ESC D` — Cursor a la izquierda (Курсор влево)
- `ESC H` — ("HOME"). Cursor a la posición inicial (Курсор в начальную позицию)
- `ESC I` — Desplazamiento del cursor una línea hacia arriba al desplazarse una línea hacia abajo (Перемещение курсора на одну строку вверх при смещении на одну строку вниз)
- `ESC Y` — Direccionamiento directo del cursor (Прямая адресация курсора)

**2. Comandos de borrado (Команды стирания)**

- `ESC J` — Borra la información desde la posición del cursor hasta el final de la pantalla (Стирает информацию от позиции курсора до конца экрана)
- `ESC K` — Borra la información desde la posición del cursor hasta el final de la línea (Стирает информацию от позиции курсора до конца строки)

**3. Comandos de impresión (Команды печати)**

- `ESC V` — Imprime la línea del cursor (Печатает строку курсора)
- `ESC W` — Paso a la impresión directa (Переход к прямой печати)
- `ESC X` — Salida de la impresión directa (Выход из прямой печати)
- `ESC ]` — Impresión de la pantalla (Печать экрана)
- `ESC ^` — Entrada en autoimpresión (Вход в автопечать)
- `ESC _` — Salida de la autoimpresión (Выход из автопечати)

**4. Comandos del juego de símbolos gráficos (Команды набора графических символов)**

- `ESC F` — Entrada en el juego de símbolos gráficos (Вход в набор графических символов)
- `ESC G` — Salida del juego de símbolos gráficos (Выход из набора графических символов)

**5. Comandos de recepción controlada (Команды управляемого приема)**

- `ESC [` — Entrada en recepción controlada (Вход в управляемый прием)
- `ESC \` — Salida de la recepción controlada (Выход из управляемого приема)

**6. Otros comandos (Прочие команды)**

- `ESC E` — Borrado (Стирание)
- `ESC a` — Borrado (Стирание)
- `ESC b` — Inicialización (Инициирование)
- `ESC c` — Activa la señal sonora (Включает звуковой сигнал)
- `ESC d` — Desactiva la señal sonora (Выключает звуковой сигнал)
- `ESC Z` — Solicitud de identificación del videoterminal (Запрос идентификации видеотерминала)

*Notas de lectura:* el título original escribe `АР-2` con letras cirílicas (`А`, `Р`); se traduce como AP-2. En el escaneo, el glifo de `ESC ]` (impresión de pantalla) parece un `1`, y el de `ESC [` un corchete izquierdo muy estrecho; se leen por su posición en la lista de comandos. Las dos entradas «Стирание» (`ESC E` y `ESC a`) figuran así, duplicadas, en el original.

---

## Página 72 (PDF 72) — Página impresa 71

![Escaneo de la página impresa 71](imagenes/Manual_usuario/pagina-072.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 71

### Apéndice 5. Correspondencia entre los signos y las coordenadas para "AP2-U" (ПРИЛОЖЕНИЕ 5. СООТВЕТСТВИЕ МЕЖДУ ЗНАКАМИ И КООРДИНАЦИАМИ ДЛЯ "АР2-У")

*Nota:* el título impreso dice `"АР2-У"` (sin guion entre `Р` y `2`, con `У` cirílica); en el contenido (PDF 4) figura como «АР-2 У». Se conserva la forma impresa aquí.

| Coordenadas de fila o columna (Координаты строки или колонки) | Signo del teclado: KOI-7 N1 (Знак клавиатуры: КОИ-7Н1) | KOI-7 N0 (КОИ-7 Н0) | Código octal del signo siguiente a la secuencia "direccionamiento directo del cursor" (Восьмиричный код знака следующего за последовательностью "прямая адресация курсора") |
|---:|---|---|---:|
| 0 | SP | SP | 040 |
| 1 | ! | ! | 041 |
| 2 | " | " | 042 |
| 3 | # | # | 043 |
| 4 | ¤ | ¤ | 044 |
| 5 | % | % | 045 |
| 6 | & | & | 046 |
| 7 | ' | ' | 047 |
| 8 | ( | ( | 050 |
| 9 | ) | ) | 051 |
| 10 | * | * | 052 |
| 11 | + | + | 053 |
| 12 | , | , | 054 |
| 13 | - | - | 055 |
| 14 | . | . | 056 |
| 15 | / | / | 057 |
| 16 | 0 | 0 | 060 |
| 17 | 1 | 1 | 061 |
| 18 | 2 | 2 | 062 |
| 19 | 3 | 3 | 063 |
| 20 | 4 | 4 | 064 |
| 21 | 5 | 5 | 065 |
| 22 | 6 | 6 | 066 |
| 23 | 7 | 7 | 067 |
| 24 | 8 | 8 | 070 |
| 25 | 9 | 9 | 071 |
| 26 | : | : | 072 |
| 27 | ; | ; | 073 |
| 28 | < | < | 074 |
| 29 | = | = | 075 |
| 30 | > | > | 076 |
| 31 | ? | ? | 077 |
| 32 | ю | Ю | 100 |
| 33 | а | A | 101 |
| 34 | б | B | 102 |
| 35 | ц | C | 103 |
| 36 | д | D | 104 |

*Notas de transcripción:* en la fila 32, columna «КОИ-7 Н0», el original imprime `Ю` mayúscula (confirmado); se conserva tal cual, aunque por el código octal `100` y la serie `@, A, B, C, D` se esperaría `@`. Las filas 33–36 de esa columna se leen como `A`, `B`, `C`, `D` latinas (la `D` de la fila 36 está muy desvaída), coherentes con la serie latina del juego N0; en la columna KOI-7 N1 son `а`, `б`, `ц`, `д` (la `ц` parece `и` por pérdida del trazo inferior). El signo `¤` de las filas 4 es el signo monetario impreso. En el encabezado original se lee «Восьмиричный» (grafía impresa, por «восьмеричный»).

---

## Página 73 (PDF 73) — Página impresa 72

![Escaneo de la página impresa 72](imagenes/Manual_usuario/pagina-073.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 72

### Apéndice 5 (continuación) (Продолжение приложения 5)

*La página no lleva título impreso: prosigue la tabla del apéndice 5 (PDF 72), con la cabecera de columnas impresa `1 2 3 4` y las coordenadas 37–79.*

| Coordenada (1) | Signo КОИ-7 Н1 (2) | Signo КОИ-7 Н0 (3) | Código octal (4) |
|---:|---|---|---:|
| 37 | е | E | 105 |
| 38 | ф | F | 106 |
| 39 | г | G | 107 |
| 40 | х | H | 110 |
| 41 | и | I | 111 |
| 42 | й | J | 112 |
| 43 | к | K | 113 |
| 44 | л | L | 114 |
| 45 | м | M | 115 |
| 46 | н | N | 116 |
| 47 | о | O | 117 |
| 48 | п | P | 120 |
| 49 | я | Q | 121 |
| 50 | р | R | 122 |
| 51 | с | S | 123 |
| 52 | т | T | 124 |
| 53 | у | U | 125 |
| 54 | ж | V | 126 |
| 55 | в | W | 127 |
| 56 | ь | X | 130 |
| 57 | ы | Y | 131 |
| 58 | з | Z | 132 |
| 59 | ш | [ | 133 |
| 60 | э | \ | 134 |
| 61 | щ | ] | 135 |
| 62 | ч | ^ | 136 |
| 63 | ъ | - | 137 |
| 64 | Ю | &#96; | 140 |
| 65 | А | a | 141 |
| 66 | Б | b | 142 |
| 67 | Ц | c | 143 |
| 68 | Д | d | 144 |
| 69 | Е | e | 145 |
| 70 | Ф | f | 146 |
| 71 | Г | g | 147 |
| 72 | Х | h | 150 |
| 73 | И | i | 151 |
| 74 | Й | j | 152 |
| 75 | К | k | 153 |
| 76 | Л | l | 154 |
| 77 | М | m | 155 |
| 78 | Н | n | 156 |
| 79 | О | o | 157 |

*Nota (Примечание):* 1) las coordenadas de fila están comprendidas entre 0 y 23 (координаты строк располагаются между 0 и 23); 2) las coordenadas de columna están comprendidas entre 0 y 79 (координаты колонок располагаются между 0 и 79).

*Notas de transcripción:* en la fila 63 (código 137) la columna КОИ-7 Н0 imprime un guion centrado `-`, no el subrayado `_` (misma particularidad que la posición `5F` de los apéndices 1–3). En la fila 64 (código 140), la columna КОИ-7 Н1 lleva `Ю` mayúscula y la columna КОИ-7 Н0 el glifo de comilla grave (&#96;), degradado como un trazo vertical partido. La columna КОИ-7 Н1 es minúscula en las filas 37–63 y mayúscula en las 64–79; la columna КОИ-7 Н0 sigue la serie latina (mayúsculas hasta la fila 63 y minúsculas desde la 65). La `ф` de la fila 38 está algo deformada.

---

## Página 74 (PDF 74) — Página impresa 73

![Escaneo de la página impresa 73](imagenes/Manual_usuario/pagina-074.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 73

### Apéndice 6. Disposición de las teclas del alfabeto latino (ПРИЛОЖЕНИЕ 6. РАСПОЛОЖЕНИЕ КЛАВИШ ЛАТИНСКОГО АЛФАВИТА)

*Diagrama del teclado (véase el escaneo).* Sobre el teclado, a la derecha, figuran los indicadores «ВНИМАНИЕ СВЯЗЬ / ALARM ENLACE» (Atención / Enlace) y dos círculos marcados «0 0».

*En cada tecla de dos rótulos se indica primero el superior y luego el inferior; las teclas con un solo rótulo se señalan como tales.*

- **Fila 1 (dígitos y símbolos):** `AP2` sobre `ESC`; `!` sobre `1`; `"` sobre `2`; `#` sobre `3`; `¤` sobre `4`; `%` sobre `5`; `&` sobre `6`; `'` sobre `7`; `(` sobre `8`; `)` sobre `9`; tecla `0` (solo rótulo inferior); `=` sobre `-`; `^` sobre `~`; `ВШ` sobre `BS`; `ПЧ` sobre `COPY`.
- **Fila 2:** tecla de tabulación (`---→`); `Q`, `W`, `E`, `R`, `T`, `Y`, `U`, `I`, `O`, `P` (rótulo único); `@` sobre `,`; `[` sobre `{`; tecla de flecha a la izquierda (`←--`); `ЗБ` sobre `DEL`.
- **Fila 3:** `УС` sobre `CTRL`; `ЗМК` sobre `LOCK`; `A`, `S`, `D`, `F`, `G`, `H`, `J`, `K`, `L` (rótulo único); `+` sobre `;`; `*` sobre `:`; `}` sobre `]`; tecla de retorno (`|←--`).
- **Fila 4:** `СБТ` sobre `SCR`; `ВР` sobre `SHIFT`; `Z`, `X`, `C`, `V`, `B`, `N`, `M` (rótulo único); `<` sobre `,`; `>` sobre `.`; `?` sobre `/`; `\` sobre `|`; tecla `-` (solo rótulo inferior); `СБР` sobre `RESET`.
- **Fila inferior:** teclas sin rótulo (barra espaciadora) y teclas de cursor `↑`, `↓`, `←--`, `--→`.

*Notas de lectura:* «ВНИМАНИЕ» y «СВЯЗЬ» significan «Atención» y «Enlace»; los rótulos ingleses impresos son `ALARM` y `ENLACE`. Se conservan las leyendas bilingües `ВШ`/`BS` (retroceso), `ПЧ`/`COPY` (copiar), `УС`/`CTRL` (control), `ЗМК`/`LOCK` (bloqueo), `СБТ`/`SCR` (sin desarrollar), `ВР`/`SHIFT` (mayúsculas), `СБР`/`RESET` (reinicio) y `ЗБ`/`DEL` (suprimir). La tecla `4` lleva el signo `¤` algo entintado; el par `^`/`~` está borroso y se lee por su forma y por el juego KOI-7 N0; la tecla `0` no lleva rótulo superior visible. Las teclas `---→`, `←--`, `|←--` y `--→` son símbolos de flecha impresos, no letras.

---

## Página 75 (PDF 75) — Página impresa 74

![Escaneo de la página impresa 74](imagenes/Manual_usuario/pagina-075.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 74

### Apéndice 7. Disposición de las teclas del alfabeto latino y del cirílico (GOST 14289-69) (ПРИЛОЖЕНИЕ 7. РАСПОЛОЖЕНИЕ КЛАВИШ ЛАТИНСКОГО АЛФАВИТА И КИРИЛЛИЦЫ (ГОСТ 14289-69))

*Diagrama del teclado combinado (véase el escaneo).* Se repiten los indicadores «ВНИМАНИЕ СВЯЗЬ / ALARM ENLACE» y los dos círculos «0 0». En cada tecla, el rótulo superior es cirílico y el inferior es latino o de control; se transcriben en ese orden.

- **Fila 1:** `AP2` sobre `ESC`; `;` sobre `+`; `1` sobre `!`; `2` sobre `"`; `3` sobre `#`; `4` sobre `¤`; `5` sobre `%`; `6` sobre `&`; `7` sobre `'`; `8` sobre `(`; `9` sobre `)`; tecla `0` (solo rótulo inferior); `-` sobre `=`; `ВШ` sobre `BS`; `ПЧ` sobre `COPY`.
- **Fila 2:** tecla de tabulación (`---→`); `Й` sobre `J`; `Ц` sobre `C`; `У` sobre `U`; `К` sobre `K`; `Е` sobre `E`; `Н` sobre `N`; `Г` sobre `G`; `Ш` sobre `[`; `Щ` sobre `]`; `З` sobre `Z`; `Х` sobre `H`; `:` sobre `*`; tecla de flecha a la izquierda (`←--`); `ЗБ` sobre `DEL`.
- **Fila 3:** `УС` sobre `CTRL`; `ЗМК` sobre `LOCK`; `Ф` sobre `F`; `Ы` sobre `Y`; `В` sobre `W`; `А` sobre `A`; `П` sobre `P`; `Р` sobre `R`; `О` sobre `O`; `Л` sobre `L`; `Д` sobre `D`; `Ж` sobre `V`; `Э` sobre `\`; `.` sobre `>`; tecla de retorno (`|←--`).
- **Fila 4:** `СБТ` sobre `SCR`; `ВР` sobre `SHIFT`; `Я` sobre `Q`; `Ч` sobre `^`; `С` sobre `S`; `М` sobre `M`; `И` sobre `I`; `Т` sobre `T`; `Ь` sobre `X`; `Б` sobre `B`; `Ю` sobre `@`; `,` sobre `<`; `/` sobre `?`; tecla `-` (solo rótulo inferior); `СБР` sobre `RESET`.
- **Fila inferior:** teclas sin rótulo (barra espaciadora) y teclas de cursor `↑`, `↓`, `←--`, `--→`.

*Notas de lectura:* la fila 1 invierte respecto del apéndice 6 la posición de dígitos y símbolos (`;`/`+`, `1`/`!`, …, `-`/`=`). En las filas de letras se leen 31 letras cirílicas: no aparecen `Ё` ni `Ъ` (ausentes del juego KOI-7). Las teclas de puntuación son `:` sobre `*` (fila 2), `.` sobre `>` (fila 3), `,` sobre `<` y `/` sobre `?` (fila 4); la tecla previa a `СБР`/`RESET` solo muestra `-` en el rótulo inferior. La `Q` bajo `Я`, la `Ж` de la fila 3 y el signo `@` bajo `Ю` están algo deformados, pero se leen por su forma y por la correspondencia con la tabla KOI-7 de los apéndices 1–2. Se conservan los rótulos de control y función del apéndice 6.

---

## Página 76 (PDF 76) — Página impresa 75

![Escaneo de la página impresa 75](imagenes/Manual_usuario/pagina-076.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 75

### Apéndice 8. Señales de la interfaz serie C2 e IRPS con la computadora (ПРИЛОЖЕНИЕ 8. СИГНАЛЫ ПОСЛЕДОВАТЕЛЬНОГО ИНТЕРФЕЙСА С2 И ИРПС С ЭВМ)

*Tabla de contactos y señales. La página numera las columnas 1–5; las columnas 3–5 se agrupan bajo «Обозначение сигнала» (Designación de la señal).*

| N.º de contacto en el conector (No. контакта в разъеме) | Denominación de la señal (Наименование сигнала) | Designación según la documentación (Обозначение сигнала по документации) | Designación en ruso (Обозначение сигнала по-русски) | Designación internacional (Обозначение сигнала международный) |
|---:|---|---|---|---|
| 1 | Puesta a tierra del chasis (Заземление корпуса) | Н 101 | - | 101 |
| 2 | Transmisión de datos (Передача данных) | Н 103 | - | 103 |
| 3 | Recepción de datos (Прием данных) | Н 104 | - | 104 |
| 4 | Solicitud de transmisión (Запрос передачи) | Н 105 | - | 105 |
| 5 | Listo para transmitir (Готов к передаче) | Н 106 | - | 106 |
| 6 | Dispositivo listo para recibir datos (Устройство готово к приему данных) | Н 107 | - | 107 |
| 7 | Puesta a tierra de la señal (Заземление сигнала) | Н 102 | - | 102 |
| 8 | Detector de la señal de línea obtenida por el canal de datos (Детектор сигнала линии, полученного по каналу данных) | Н 109 | - | 109 |
| 9 | Control por paridad (Контроль по паритету) | CPAR* | - | - |
| 10 | Tipos de paridad (Типы паритета) | TPAR* | - | - |
| 11 | - | - | - | - |
| 12 | Detector de la señal de línea obtenida por el canal de retorno (Детектор сигнала линии, полученного по каналу возврата) | Н 122 | - | 122 |
| 13 | Canal de retorno listo (Канал возврата готов) | Н 121 | - | 121 |
| 14 | Transmisión de datos por el canal de retorno (Передача данных по каналу возврата) | Н 118 | - | 118 |
| 15 | IRPS habilitado (ИРПС разрешен) | HIRPS* | | |
| 16 | Recepción de datos por el canal de retorno (Прием данных по каналу возврата) | Н 119 | - | 119 |
| 17 | Dato recibido + (Полученное данное +) | RX+ | ПрД+ | Rx+ |
| 18 | Dato recibido - (Полученное данное -) | RX- | ПрД- | Rx- |
| 19 | Solicitud de transmisión por el canal de retorno (Запрос передачи по каналу возврата) | Н 120 | - | 120 |
| 20 | Conexión del dispositivo de datos a la línea (Подключение устройства данных к линии) | Н 108 | - | 108 |
| 21 | Lógica de IRPS (Логика ИРПС) | LIRPS* | | |
| 22 | Datos transmitidos + (Передаваемые данные +) | TX+ | ПД+ | Tx+ |
| 23 | Datos transmitidos - (Передаваемые данные -) | TX- | ПД- | Tx- |

*Notas de lectura:* la columna «по документации» mezcla la serie `Н 101`–`Н 122` (con `Н` cirílica y un espacio antes del número) con designaciones latinas provistas de asterisco (`CPAR*`, `TPAR*`, `HIRPS*`, `LIRPS*`; la `С`/`Р` de las dos primeras es visualmente idéntica a la cirílica, pero la serie con `R`/`T`/`H`/`L` es latina). La columna «по-русски» solo lleva texto en las filas 17–18 (`ПрД+`, `ПрД-`) y 22–23 (`ПД+`, `ПД-`). Las filas 15 y 21 no llevan guion en las columnas 4 y 5: quedan en blanco en el original. La fila 11 no tiene nombre de señal y muestra guiones en las columnas 2–5. En la columna internacional se distingue `Rx+`/`Rx-` y `Tx+`/`Tx-` (con `x` minúscula) frente a `RX+`/`RX-` y `TX+`/`TX-` (mayúsculas) de la columna 3.

---

## Página 77 (PDF 77) — Página impresa 76

![Escaneo de la página impresa 76](imagenes/Manual_usuario/pagina-077.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 76

### Apéndice 8 (continuación). Notas (Примечание)

*La página no lleva título impreso: prosigue el apéndice 8 con las notas relativas a la tabla anterior.*

**Nota (Примечание).**

1) En el conector de la interfaz IRPS, puentear los contactos 5, 8 y 20 (В разъеме интерфейса ИРПС замкнуть контакты 5,8 и 20); además, puentear el contacto 7 con el 15 (кроме того замкнуть контакт 7 с 15).
2) Si la lógica de la interfaz es negativa (Если логика интерфейса является отрицательной), deben puentearse los contactos 7 y 21 (то следует замкнуть контакты 7 и 21).
3) Si no se utiliza el módem (Если модем не используется), se puentean los contactos 5, 8 y 20 en el conector del cable de la interfaz C2 (то замыкаются контакты 5,8 и 20 на разъеме кабеля интерфейса С2).
4) Para establecer el control por paridad en la transmisión (Для установления контроля по паритету в передаче), deben unirse los contactos 7 y 9 (должны соединиться контакты 7 и 9).
5) Si se establece el control por paridad (Если установлен контроль по паритету), este será par (он будет четным); en caso contrario hay que unir los contactos 7 y 10 (иначе надо соединить контакты 7 и 10), y entonces será impar (тогда он будет нечетным).

Si no se establece el control por paridad (Если контроль по паритету не установлен), la transmisión es de ocho bits (передача является восьмибитовой) y el bit más significativo se encuentra en «"0"» (и старший бит находится в "0"); si se unen los contactos 7 y 10 (в случае соединения контактов 7 и 10), el bit más significativo será «"1"» (старший бит будет "1").

*Nota de lectura:* el original escribe varias comas sin espacio detrás (`5,8`, `отрицательной,то`, `четным,иначе`, `10,тогда`, `установлен,передача`, `не установлен,передача`); la traducción normaliza la puntuación. En la nota 1, entre «с» y «15» hay una pequeña mancha de tinta (se lee `7 с 15`).

---

## Página 78 (PDF 78) — Página impresa 77

![Escaneo de la página impresa 77](imagenes/Manual_usuario/pagina-078.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 77

### Apéndice 9. Señales de la interfaz paralela IRPR con la computadora (ПРИЛОЖЕНИЕ 9. СИГНАЛЫ ПАРАЛЛЕЛЬНОГО ИНТЕРФЕЙСА ИРПР С ЭВМ)

*Tabla de contactos y señales. La página numera las columnas 1–5; las columnas 3–5 se agrupan bajo «Обозначение сигнала» (Designación de la señal). Las comillas `"` de las filas 2–3, 11–16 y 21–26 son signos de repetición (ídem) del nombre de la señal anterior.*

| N.º de contacto (No. контакта) | Denominación de la señal (Наименование сигнала) | Designación según la documentación (Обозначение сигнала по документации) | Designación rusa (Обозначение сигнала русское) | Designación internacional (Обозначение сигнала международное) |
|---:|---|---|---|---|
| 1 | Puesta a tierra del chasis (Заземление корпуса) | S | Э | S |
| 2 | " | S | Э | S |
| 3 | " | S | Э | S |
| 4 | Solicitud del receptor externo (Запрос внешнего приемника) | AC-SO* | ЭП-И | AC-S |
| 5 | Disponibilidad de la fuente (Готовность источника) | SO-SO* | ГИ-И | SO-S |
| 6 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | Z |
| 7 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | Z |
| 8 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | Z |
| 9 | Estrobación de los datos de salida (Строб данных выхода) | SC-SO* | СТР-И | SC-S |
| 10 | Datos de salida (Выходные данные) | DO-SO* | ДО-И | DO-S |
| 11 | " | D1-SO* | Д1-И | D1-S |
| 12 | " | D2-SO* | Д2-И | D2-S |
| 13 | " | D3-SO* | Д3-И | D3-S |
| 14 | " | D4-SO* | Д4-И | D4-S |
| 15 | " | D5-SO* | Д5-И | D5-S |
| 16 | " | D6-SO* | Д6-И | D6-S |
| 17 | Bit de paridad de los datos de salida (Бит четности выходных данных) | DP-SO* | КПО-И | DPO-S |
| 18 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | S |
| 19 | Estrobación de los datos de entrada (Строб входных данных) | SC-A* | СТР-П | SC-A |
| 20 | Dato de entrada (Входное данное) | DO-A* | ДО-П | DO-A |
| 21 | " | D1-A* | Д1-П | D1-A |
| 22 | " | D2-A* | Д2-П | D2-A |
| 23 | " | D3-A* | Д3-П | D3-A |
| 24 | " | D4-A* | Д4-П | D4-A |
| 25 | " | D5-A* | Д5-П | D5-A |
| 26 | " | D6-A* | Д6-П | D6-A |
| 27 | Bit de paridad del dato de entrada (Бит четности входного данного) | DPO-A* | КПО-П | DPO-A |
| 28 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | Z |
| 29 | Disponibilidad de la entrada del artículo (Готовность входа изделия) | AO-A* | ГП-П | AO-A |
| 30 | Solicitud del receptor (Запрос приемника) | AC-A | ЭП-П | AC-A |
| 31 | Error de paridad (Ошибка четности) | A1-A* | СП1-П | A1-A |
| 32 | - | - | - | - |
| 33 | Presencia de control en los datos de entrada (Наличие контроля во входных данных) | S1-A* *(reconstruido)* | СИ1-П | S1-A* |

*Notas de lectura:* en la fila 33, la celda de la columna «по документации» está casi borrada (solo quedan trazos sueltos compatibles con `1`, `-` y `A`); se reconstruye como `S1-A*` por la columna internacional (`S1-A*`) y la rusa (`СИ1-П`). La fila 32 solo contiene guiones en las columnas 2–5. En la fila 18, la columna internacional imprime `S` (no `Z`, como en las filas 6–8 y 28, dedicadas también a «Заземление сигнала»); se conserva la `S` impresa. Las comillas `"` de las filas 2–3, 11–16 y 21–26 repiten el nombre de la señal anterior. El asterisco figura en la columna internacional de la fila 33 (`S1-A*`), mientras que en las filas 29–31 la columna internacional no lo lleva (`AO-A`, `AC-A`, `A1-A`) y sí lo lleva la columna «по документации» (`AO-A*`, `AC-A`, `A1-A*`).

## Página 79 (PDF 79) — Página impresa 78

![Escaneo de la página impresa 78](imagenes/Manual_usuario/pagina-079.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 78

### Apéndice 9 (continuación). Señales de la interfaz paralela IRPR con la computadora (ПРИЛОЖЕНИЕ 9, продолжение)

*Continuación de la tabla del apéndice 9. La página no imprime título ni los nombres de las columnas; solo repite los números `1`–`5`, que remiten a las columnas de la página anterior (PDF 78): n.º de contacto, denominación de la señal y, bajo «Обозначение сигнала», designación según documentación, rusa e internacional.*

| N.º de contacto (No. контакта) | Denominación de la señal (Наименование сигнала) | Designación según la documentación (Обозначение сигнала по документации) | Designación rusa (Обозначение сигнала русское) | Designación internacional (Обозначение сигнала международное) |
|---:|---|---|---|---|
| 34 | Atención (Внимание) | S2-A | СИ2-П | S2-A* |
| 35 | Presencia de control en los datos de salida (Наличие контроля в выходных данных) | S1-S | СИ1-П | S1-SO* |
| 36–50 | Libres (Свободные) | | | |

*Notas de lectura:* la fila 36–50 ocupa una sola línea en el original («36-50 Свободные»), con las columnas 3–5 vacías. En la fila 34, la columna 3 imprime `S2-A` sin asterisco y la internacional `S2-A*`; en la fila 35, la columna 3 imprime `S1-S` (sin asterisco) y la internacional `S1-SO*` (con letra `O`). Se conservan esas diferencias tal como aparecen.

## Página 80 (PDF 80) — Página impresa 79

![Escaneo de la página impresa 79](imagenes/Manual_usuario/pagina-080.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 79

### Apéndice 10. Señales de la interfaz con el dispositivo de impresión (ПРИЛОЖЕНИЕ 10. СИГНАЛЫ ИНТЕРФЕЙСА С ПЕЧАТАЮЩИМ УСТРОЙСТВОМ)

*Tabla de contactos y señales (23 filas; columnas `1`–`5`: n.º de contacto en el conector, denominación de la señal y, bajo «Обозначение сигнала», designación según documentación, rusa e internacional).*

| N.º de contacto en el conector (No. контакта на разъеме) | Denominación de la señal (Наименование сигнала) | Designación según la documentación (Обозначение сигнала по документации) | Designación rusa (Обозначение сигнала русское) | Designación internacional (Обозначение сигнала международное) |
|---:|---|---|---|---|
| 1 | Puesta a tierra de la señal (Заземление сигнала) | Z | ОВ | Z |
| 2 | Puesta a tierra de protección (Защитное заземление) | S | Э | S |
| 3 | Dato de salida (Данное выхода) | DO-S1* | ДО | DO |
| 4 | " | D1-S1* | Д1 | D1 |
| 5 | " | D2-S1* | Д2 | D2 |
| 6 | " | D3-S1* | Д3 | D3 |
| 7 | " | D4-S1* | Д4 | D4 |
| 8 | " | D5-S1* | Д5 | D5 |
| 9 | " | D6-S1* | Д6 | D6 |
| 10 | Bit de paridad del dato de salida (Бит четности выходного данного) | DPO-S1* | КПО | DPO |
| 11 | Estrobación del dato de salida (Строб выходного данного) | SC-S1* | СТР | SC |
| 12 | Solicitud del dispositivo de impresión (Запрос печатающего устройства) | AC-S1* | ЗП | AC |
| 13 | Fallo del dispositivo de impresión (Сбой печатающего устройства) | A2-S1* | СП2 | A2 |
| 14 | Fin del papel (Конец бумаги) | A4-S1* | СП4 | A4 |
| 15 | Presencia del bit de paridad (Наличие бита четности) | S1-S1* | СИ1 | S1 |
| 16 | Búfer no lleno (Незаполненный буфер) | A3-S1* | СП3 | A3 |
| 17 | Disponibilidad del dispositivo de impresión (Готовность печатающего устройства) | A0-S1* | ГИ | O |
| 18 | - | - | | |
| 19 | - | - | | |
| 20 | - | - | | |
| 21 | - | - | | |
| 22 | - | - | | |
| 23 | - | - | | |

*Notas de lectura:* en las filas 4–9 el original imprime dos comillas de repetición («" "»), una bajo cada palabra de «Данное выхода»; aquí se conserva una comilla `"` en la columna de denominación, según el criterio de las tablas anteriores. En las filas 18–23 hay un guion en las columnas 2 y 3 y las columnas 4–5 están vacías. En la fila 17, la columna 3 imprime `A0-S1*` (con cero, conforme a `A0 - S1*` de §4.5, PDF 21) y la columna internacional imprime `O` (letra de forma ovalada, como la `O` de `DPO`), no el dígito `0`; se conservan `A0-S1*` y `O`. En la fila 15 la columna 3 imprime `S1-S1*` (con asterisco) y la internacional `S1` (sin asterisco).

## Página 81 (PDF 81) — Página impresa 80

![Escaneo de la página impresa 80](imagenes/Manual_usuario/pagina-081.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 80

### Apéndice 11. Tabla de código del juego especial de signos y símbolos gráficos (ПРИЛОЖЕНИЕ 11. КОДОВАЯ ТАБЛИЦА СПЕЦИАЛЬНОГО НАБОРА ЗНАКОВ И ГРАФИЧЕСКИХ СИМВОЛОВ)

*Tabla de 128 celdas dispuesta en 8 columnas (`00`–`07`, semibyte superior) y 16 filas (`0`–`F`, semibyte inferior). Las celdas vacías indican que no se imprime signo. Los símbolos gráficos especiales se transcriben con su forma visible o, cuando no se identifican con un signo tipográfico inequívoco, se describen en las notas.*

| Código | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
|---:|---|---|---|---|---|---|---|---|
| 0 | | SGM | SP | 0 | @ | P | ♦ | —⁵ |
| 1 | | XON | ! | 1 | A | Q | █ | —⁶ |
| 2 | | | " | 2 | B | R | 1/ | —⁷ |
| 3 | | XOFF | # | 3 | C | S | 3/ | —⁸ |
| 4 | | | $ | 4 | D | T | 5/ | ₀ |
| 5 | | | % | 5 | E | U | 7/ | ₁ |
| 6 | | | & | 6 | F | V | ° | ₂ |
| 7 | BEL | | ' | 7 | G | W | ± | ₃ |
| 8 | BS | | ( | 8 | H | X | → | ₄ |
| 9 | HT | | ) | 9 | I | Y | ... | ₅ |
| A | LF / RGM | | * | : | J | Z | ÷ | ₆ |
| B | | ESC | + | ; | K | [ | ↓ | ₇ |
| C | | | , | < | L | `\` | —¹ | ₈ |
| D | CR | | - *(reconstruido)* | = | M | ] | —² | ₉ |
| E | | | . | > | N | | —³ | [glifo especial] *(dudoso)* |
| F | | | / | ? | O | | —⁴ | DEL |

*Notas de lectura:*
- **Columnas 00–01:** `BEL`, `BS`, `HT`, `LF / RGM`, `CR` (col. 00) y `SGM`, `XON`, `XOFF`, `ESC` (col. 01); el resto de celdas no tiene signo impreso. La barra inclinada de `LF / RGM` aparece separada por espacios en el original.
- **Columna 02:** la fila `D` está casi borrada (solo quedan motas); se reconstruye como `-` por la secuencia de signos (`0x2D`).
- **Columna 03:** dígitos `0`–`9` y signos `:`, `;`, `<`, `=`, `>`, `?`.
- **Columna 04:** `@`, `A`–`Z` (la fila `F` es una `O` de trazo rectangular, no `D`).
- **Columna 05:** `P`–`Z`, `[`, `\`, `]`; las filas `E` y `F` están vacías (no se imprimen `^` ni `_`). La barra invertida se muestra como `` `\` ``.
- **Columna 06 (símbolos gráficos):** fila 0, rombo negro (`♦`); fila 1, bloque sólido (`█`); filas 2–5, cuatro glifos compuestos por un numerador (`1`, `3`, `5`, `7`) y una barra oblicua larga descendente, sin denominador visible (se transcriben como `1/`, `3/`, `5/`, `7/`); fila 6, pequeño círculo elevado leído como signo de grado (`°`); fila 7, `±`; fila 8, flecha a la derecha (`→`); fila 9, puntos suspensivos (`...`); fila A, `÷`; fila B, flecha hacia abajo (`↓`).
- **Barras horizontales (col. 06, filas C–F, y col. 07, filas 0–3):** ocho segmentos horizontales cortos impresos a ocho alturas sucesivas, de arriba abajo. Se marcan `—¹` a `—⁸` (el superíndice indica el orden de altura, no es un signo impreso): `—¹` = col. 06 fila C; `—²` = col. 06 fila D; `—³` = col. 06 fila E; `—⁴` = col. 06 fila F; `—⁵` = col. 07 fila 0; `—⁶` = col. 07 fila 1; `—⁷` = col. 07 fila 2; `—⁸` = col. 07 fila 3.
- **Columna 07:** filas 4–D, dígitos pequeños en subíndice `0`–`9` (`₀`–`₉`); fila E, glifo especial no identificado, de aspecto semejante a un «6» con un pequeño trazo inferior independiente, marcado como dudoso; fila F, `DEL`.

## Página 82 (PDF 82) — Página impresa 81

![Escaneo de la página impresa 81](imagenes/Manual_usuario/pagina-082.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 81

### Apéndice 12. Matrices de puntos del generador de caracteres (ПРИЛОЖЕНИЕ 12. ТОЧЕЧНЫЕ МАТРИЦЫ ГЕНЕРАТОРА ЗНАКОВ)

*Tabla gráfica de matrices de puntos del generador de caracteres. Esta página contiene los códigos `00`–`3F`, dispuestos en 8 filas de 8 celdas (`00`–`07`, `08`–`0F`, …, `38`–`3F`). Cada celda muestra la matriz de puntos con que se forma el signo (rejilla de 5 × 7 puntos). Las primeras dos filas (`00`–`0F`) y la tercera (`10`–`1F`) corresponden a representaciones gráficas de códigos de control; las filas `20`–`3F` incluyen el espacio, signos de puntuación, símbolos y los dígitos `0`–`9`.*

*Las matrices se reproducen en el escaneo; no se transcriben punto a punto. Algunas celdas están desvaídas o incompletas en el original.*

## Página 83 (PDF 83) — Página impresa 82

![Escaneo de la página impresa 82](imagenes/Manual_usuario/pagina-083.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 82

### Apéndice 12 (continuación). Matrices de puntos del generador de caracteres (ПРИЛОЖЕНИЕ 12, продолжение)

*Continuación de la tabla, sin título impreso. Códigos `40`–`7F` en 8 filas de 8 celdas (`40`–`47`, …, `78`–`7F`): letras latinas mayúsculas y minúsculas, signos de puntuación y símbolos gráficos. Cada celda contiene la matriz de puntos de 5 × 7 del signo correspondiente.*

*Las matrices se reproducen en el escaneo; no se transcriben punto a punto.*

## Página 84 (PDF 84) — Página impresa 83

![Escaneo de la página impresa 83](imagenes/Manual_usuario/pagina-084.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 83

### Apéndice 12 (continuación). Matrices de puntos del generador de caracteres (ПРИЛОЖЕНИЕ 12, продолжение)

*Continuación de la tabla, sin título impreso. Códigos `80`–`BF` en 8 filas de 8 celdas (`80`–`87`, …, `B8`–`BF`). La página repite el esquema de la primera mitad de la tabla: representaciones gráficas de códigos de control y símbolos especiales en las primeras filas, y signos de puntuación, símbolos y dígitos en las restantes.*

*Las matrices se reproducen en el escaneo; no se transcriben punto a punto.*

## Página 85 (PDF 85) — Página impresa 84

![Escaneo de la página impresa 84](imagenes/Manual_usuario/pagina-085.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 84

### Apéndice 12 (continuación y final). Matrices de puntos del generador de caracteres (ПРИЛОЖЕНИЕ 12, продолжение)

*Continuación y final de la tabla, sin título impreso. Códigos `C0`–`FF` en 8 filas de 8 celdas (`C0`–`C7`, …, `F8`–`FF`): letras cirílicas mayúsculas y minúsculas, signos de puntuación y símbolos. Con esta página termina el apéndice 12.*

*Las matrices se reproducen en el escaneo; no se transcriben punto a punto.*

## Página 86 (PDF 86) — Página impresa 85

![Escaneo de la página impresa 85](imagenes/Manual_usuario/pagina-086.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 85

### Apéndice 13. Información sobre el conmutador y los puentes del bloque lógico SM 7213.01 (ПРИЛОЖЕНИЕ 13. ИНФОРМАЦИЯ О ПЕРЕКЛЮЧАТЕЛЕ И ПЕРЕМЫЧКАХ ЛОГИЧЕСКОГО БЛОКА СМ 7213.01)

*Tabla de 5 columnas: denominación del parámetro, designación del conmutador o puente, posiciones de conexión, característica seleccionada y variante en que se utiliza. En las celdas con varias posiciones, cada línea de las columnas 3–4 corresponde a la línea de la misma altura de la otra columna.*

| Denominación (Наименование) | Designación (Обозначение) | Conexiones (Включения) | Característica seleccionada (Выбранная характеристика) | Variante en que se utiliza (Вариант, где используется) |
|---|---|---|---|---|
| Videopatrón (Видеопатрон) | ХА1 conmutador (переключатель) | V<br>P | Imagen normal (Нормальное изображение)<br>Videopatrón (Видеопатрон) | |
| Señal A0- del dispositivo de impresión (ПУ) (Сигнал А0- от печатающего устройства (ПУ)) | ХА2 | Ninguna (Никакого)<br>1 junto con 2 (1 вместе с 2) | Dispositivo de impresión con A0- (ПУ с А0-)<br>Dispositivo de impresión sin A0- (ПУ без А0-) | |
| Señal A3 del dispositivo de impresión (ПУ) (Сигнал А3 от ПУ) | ХА3 | Ninguna (Никакого)<br>1 junto con 2 (1 вместе с 2) | Dispositivo de impresión con A3- (ПУ с А3-)<br>Dispositivo de impresión sin A3- (ПУ без А3-) | |
| Lógica de la señal AC- del dispositivo de impresión (ПУ) (Логика сигнала АС- от ПУ) | ХА4 | 1 junto con 2 (1 вместе с 2)<br>1 junto con 3 (1 вместе с 3) | Nivel inferior activo (Действительный нижний уровень)<br>Nivel superior activo (Действительный верхний уровень) | |
| Sincroimpulso para 75–200 baudios (Синхроимпульс для 75-200 бод) | ХА5 | 1 junto con 2 (1 вместе с 2)<br>1 junto con 1 (1 вместе с 1) | Sincroimpulso para 75 (Синхроимпульс для 75)<br>Sincroimpulso para 200 (Синхроимпульс для 200) | Para la interfaz serie (Для последовательного интерфейса) |
| Tipo de transmisor IRPS (Тип передатчика ИРПС) | ХА6, ХА7 | Ninguno (никакого)<br>1 junto con 2 (1 вместе с 2) | Transmisor pasivo (Передатчик пассивный)<br>Transmisor activo (Передатчик активный) | Para la interfaz serie (Для последовательного интерфейса) |
| Tipo de receptor IRPS (Тип приемника ИРПС) | ХА8, ХА9 | Ninguno (никакого)<br>1 junto con 2 (1 вместе с 2) | Receptor pasivo (Приемник пассивный)<br>Transmisor activo (Передатчик активный) | Para la interfaz serie (Для последовательного интерфейса) |
| Juego de caracteres (Набор знаков) | ХА10 | Ninguno (никакого)<br>1 junto con 2 (1 вместе с 2)<br>1 junto con 3 (1 вместе с 3) | Cirílico (КОИ-7-Н1)<br>Combinado (КОИ-7-Н2)<br>Latino (КОИ-7-Н0) | |

*Notas de lectura:* en la fila del sincroimpulso, el original imprime `1 вместе с 1` para el sincroimpulso de 200 (así, «1 junto con 1»); se conserva tal cual. En la fila del tipo de receptor IRPS, la segunda característica dice `Передатчик активный` («Transmisor activo») en lugar de «Receptor activo»; se conserva la lectura del original y se advierte de la probable errata.

## Página 87 (PDF 87) — Página impresa 86

![Escaneo de la página impresa 86](imagenes/Manual_usuario/pagina-087.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 86

### Apéndice 13 (continuación). Información sobre el conmutador y los puentes del bloque lógico SM 7213.01 (ПРИЛОЖЕНИЕ 13, продолжение)

*Continuación y final de la tabla, sin título impreso; se repiten los números de columna `1`–`5`.*

| Denominación (Наименование) | Designación (Обозначение) | Conexiones (Включения) | Característica seleccionada (Выбранная характеристика) | Variante en que se utiliza (Вариант, где используется) |
|---|---|---|---|---|
| Velocidades de transmisión/recepción (Скорости передачи/приема) | ХА11 | СТ junto con uno de los contactos digitales (*) (СТ вместе с одним из цифровых контактов(*))<br>CR junto con uno de los contactos digitales (*) (CR вместе с одним из цифровых контактов(*)) | velocidad de transmisión (скорость передачи)<br>Velocidad de transmisión (Скорость передачи) | Para la interfaz serie (Для последовательного интерфейса)<br>Para la interfaz serie (Для последовательного интерфейса) |

(*) **Nota (Примечание):** «Выбранная скорость соответствует цифре контактов, в бодах» — la velocidad elegida corresponde a la cifra de los contactos, en baudios.

*Notas de lectura:* el original imprime `СТ` (cirílico) en la primera posición y `CR` (latino) en la segunda; se conservan ambas grafías. La primera característica empieza con minúscula (`скорость передачи`) y la segunda con mayúscula (`Скорость передачи`), tal como se imprimen.

## Página 88 (PDF 88) — Página impresa 87

![Escaneo de la página impresa 87](imagenes/Manual_usuario/pagina-088.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 87

### Apéndice 14. Breve descripción de los comandos directos del videoterminal (ПРИЛОЖЕНИЕ 14. КРАТКОЕ ОПИСАНИЕ ПРЯМЫХ КОМАНД ВИДЕОТЕРМИНАЛА)

*Tabla de comandos directos. Columnas: mnemónico del código (ruso e internacional), tecla para generarlo con CTRL, tecla de estado y función.*

| Mnemónico del código (Мнемон. код): ruso (рус) | Mnemónico del código: internacional (меж) | Tecla para generar con CTRL (Клавиша для ген. с CTRL) | Tecla de estado (Сост. клавиша) | Función (Функция) |
|---|---|---|---|---|
| ЗВ | BEL | G | - | Activa una vez la señal sonora (Однократно включает звуковой сигнал) |
| ВШ | BS | H | BS | Desplaza el cursor una posición a la izquierda (ВШ), salvo cuando el cursor está en la primera columna. En ese caso el cursor permanece inmóvil (Перемещает курсор на одну позицию влево, (ВШ) за исключением случая, когда курсор находится в первой колонке. В этом случае курсор остается неподвижным) |
| ГТ | HT | I | `-->\|` | Desplaza el cursor a la derecha hasta la siguiente posición de tabulación (Перемещает курсор вправо до следующей позиции табулостопа) |
| ПС | LF<br>(RGM) | J | `\|<--\|` | Desplaza el cursor a la siguiente línea de la misma columna. Si el cursor está en la última línea de la pantalla, se produce el desplazamiento de toda la información una línea hacia arriba (ROLL-UP). Si el dispositivo está en modo gráfico, se interpreta como salida del modo gráfico y LF (ПС) no se ejecuta (Перемещает курсор к следующей строке той же колонки. Если курсор находится в последней строке экрана, происходит смещение всей информации на одну строку вверх (ROLL-UP). Если устройство находится в графическом режиме, интерпретируется как выход из графического режима, и LF (ПС) не выполняется) |
| ВК | CR | M | *(símbolo casi borrado)* | Desplaza el cursor a la posición inicial de la línea (Перемещает курсор к начальной позиции строки) |
| | (SGM) | F | - | Se utiliza para entrar en el modo gráfico (Используется для входа в графический режим) |
| СУ1 | XON | Q | - | Solicitud de reanudar la transmisión de información entre la computadora y el videoterminal (Запрос возобновить передачу информации между ЭВМ и терминалом) |
| СУ3 | XOFF | S | - | Solicitud de cancelar la transmisión de información entre la computadora y el videoterminal (Запрос отменить передачу информации между ЭВМ и терминалом) |
| АР2 | ESC | [ | ESC | Introducción de la secuencia AP-2 (Ввод последовательности АР-2) |

*Notas de lectura:* en la fila `ПС` el original escribe la función rusa con «ROLL-UP» entre paréntesis y, a continuación, el párrafo del modo gráfico. En la columna de tecla de estado, las teclas `ГТ` y `ПС` están representadas por símbolos de flecha formados con guiones y barras verticales: `-->|` (hacia la derecha hasta la barra) y `|<--|` (barra, flecha a la izquierda y barra). La tecla de estado de `ВК` está casi borrada (solo quedan trazos sueltos) y se marca como dudosa; la de `(SGM)` es un guion muy tenue, que se restituye como `-`. La fila de `(SGM)` no lleva mnemónico cirílico: en el original solo figura `(SGM)` en la columna internacional. El mnemónico `АР2` se conserva con letras cirílicas, y `AP-2` en la traducción de la función, tal como aparecen.

## Página 89 (PDF 89) — Página impresa 88

![Escaneo de la página impresa 88](imagenes/Manual_usuario/pagina-089.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 88

### Apéndice 15. Descripción de los comandos del modo gráfico (ПРИЛОЖЕНИЕ 15. ОПИСАНИЕ КОМАНД ГРАФИЧЕСКОГО РЕЖИМА)

*Tabla de comandos del modo gráfico. Columnas: teclas para generar el comando, código hexadecimal, función ejecutada y observación.*

| Teclas para generar (Клавиши для генерирования) | Código hexadecimal (Код шестнадцатеричный) | Función ejecutada (Выполняемая функция) | Observación (Примечание) |
|---|---|---|---|
| CTRL P | 10 | Entrada en gráficos (Вход в графику) | Comandos que fijan el modo de trabajo (Команды задающие режим работы) |
| CTRL J | 0A | Salida de gráficos (Выход из графики) | |
| SP | 20 | Permitir la visualización (Разрешить отображение) | |
| ! | 21 | Prohibir la visualización (Запретить отображение) | |
| # | 23 | Inversión de la visualización (Инверсия отображение) | |
| ¤ | 24 | Encender el cursor gráfico (Зажечь графический курсор) | |
| % | 25 | Apagar el cursor gráfico (Погасить графический курсор) | |
| & | 26 | Encender el punto (Зажечь точку) | |
| ' | 27 | Apagar el punto (Погасить точку) | |
| " | 22 | Borrar el contenido de la pantalla (Стереть содержимое экрана) | |
| ( | 28 | Desplazamiento por +X (Перемещение по +X) | Comandos de desplazamiento por los ejes de coordenadas (Команды перемещений по осям координат) |
| ) | 29 | Desplazamiento por -X (Перемещение по -X) | |
| * | 2A | Desplazamiento por +X,+Y (Перемещение по +X,+Y) | |
| + | 2B | Desplazamiento por -X,-Y (Перемещение по -X,-Y) | |
| , | 2C | Desplazamiento por +Y (Перемещение по +Y) | |
| - | 2D | Desplazamiento por -Y (Перемещение по -Y) | |
| . | 2E | Desplazamiento por -X +Y (Перемещение по -X +Y) | |
| / | 2F | Desplazamiento por +X -Y (Перемещение по +X -Y) | |
| | 3X | Posicionamiento: puntos en X (Позиционирование: точки в X) | Comandos de posicionamiento del cursor gráfico (Команды позиционирования графического курсора) |
| | 4X | Posicionamiento: grupo en X (группа в X) | |
| | 5X | Posicionamiento: grupo en X (группа в X) | |
| | 6Y | Posicionamiento: puntos en Y (точки в Y) *(en el original, «точки в У»)* | |
| | 7Y | Posicionamiento: grupo en Y (группа в Y) | |

*Nota impresa al pie:* «Примечание: X и Y - шестнадцатеричные значения от "0" до "F" (См. прилож. 16)» — Nota: X e Y son valores hexadecimales de "0" a "F" (véase el apéndice 16).

*Notas de lectura:* la tecla del código `24` es el signo monetario `¤` (no `$`), coherente con las tablas KOI-7 y el apéndice 11; el glifo está algo degradado. La tecla del código `27` es una comilla simple `'` apenas visible (se restituye por el código y la secuencia). La tecla del código `2C` (coma) aparece impresa como un punto sin cola visible; la del `2E` es un punto. La función del código `23` dice `Инверсия отображение` (no «отображения»), tal como se imprime. En las filas `2E` y `2F` las fórmulas se imprimen sin coma entre los sumandos (`-X +Y`, `+X -Y`). En la fila `5X` el original repite `группа в X` (igual que `4X`), probable errata por `группа в Y`; se conserva lo impreso. Las filas de posicionamiento llevan las columnas de tecla y código con los códigos `3X`–`7Y` y el rótulo «Позиционирование:» encabezando la función; el original no imprime teclas en esas filas.

## Página 90 (PDF 90) — Página impresa 89

![Escaneo de la página impresa 89](imagenes/Manual_usuario/pagina-090.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 89

### Apéndice 16. Tablas de comandos de posicionamiento directo del cursor gráfico (ПРИЛОЖЕНИЕ 16. ТАБЛИЦЫ КОМАНД ПРЯМОГО ПОЗИЦИОНИРОВАНИЯ ГРАФИЧЕСКОГО КУРСОРА)

#### Posicionamiento por el eje X (Позиционирование по оси X)

*La tabla original tiene dos bloques: a la izquierda, los puntos `1`–`16` con su tecla y código; a la derecha, los grupos en pares (`1`/`17`, `2`/`18`, …, `16`/`32`) con sus dos teclas y sus dos códigos. Aquí se desdoblan las tres columnas derechas para mayor claridad.*

| Punto (Точка) | Tecla correspondiente (Соответствующая клавиша) | Código hexadecimal (Шестнадцатеричный код) | Grupo (Группа) | Tecla correspondiente (Соответствующая клавиша) | Código hexadecimal (Шестнадцатеричный код) | Grupo (Группа) | Tecla correspondiente (Соответствующая клавиша) | Código hexadecimal (Шестнадцатеричный код) |
|---:|---|---|---:|---|---|---:|---|---|
| 1 | 0 | 30 | 1 | @ | 40 | 17 | P | 50 |
| 2 | 1 | 31 | 2 | A | 41 | 18 | Q | 51 |
| 3 | 2 | 32 | 3 | B | 42 | 19 | R | 52 |
| 4 | 3 | 33 | 4 | C | 43 | 20 | S | 53 |
| 5 | 4 | 34 | 5 | D | 44 | 21 | T | 54 |
| 6 | 5 | 35 | 6 | E | 45 | 22 | U | 55 |
| 7 | 6 | 36 | 7 | F | 46 | 23 | V | 56 |
| 8 | 7 | 37 | 8 | G | 47 | 24 | W | 57 |
| 9 | 8 | 38 | 9 | H | 48 | 25 | X | 58 |
| 10 | 9 | 39 | 10 | I | 49 | 26 | Y | 59 |
| 11 | : | 3A | 11 | J | 4A | 27 | Z | 5A |
| 12 | ; | 3B | 12 | K | 4B | 28 | [ | 5B |
| 13 | < | 3C | 13 | L | 4C | 29 | `\` | 5C |
| 14 | = | 3D | 14 | M | 4D | 30 | ] | 5D |
| 15 | > | 3E | 15 | N | 4E | 31 | ^ | 5D *(sic; se esperaría `5E`)* |
| 16 | ? | 3F | 16 | O | 4F | 32 | _ | 5F |

#### Posicionamiento por el eje Y (Позиционирование по оси Y)

*A la izquierda, los puntos `1`–`16` con su tecla y código; a la derecha, los grupos `1`–`16` con su tecla y código (en el original, el bloque derecho solo presenta una columna de grupo, numerada `1`–`16`).*

| Punto (Точка) | Tecla correspondiente (Соответствующая клавиша) | Código hexadecimal (Шестнадцатеричный код) | Grupo (Группа) | Tecla correspondiente (Соответствующая клавиша) | Código hexadecimal (Шестнадцатеричный код) |
|---:|---|---|---:|---|---|
| 1 | | 60 | 1 | p | 70 |
| 2 | a | 61 | 2 | q | 71 |
| 3 | b | 62 | 3 | r | 72 |
| 4 | c | 63 | 4 | s | 73 |
| 5 | d | 64 | 5 | t | 74 |
| 6 | e | 65 | 6 | u | 75 |
| 7 | f | 66 | 7 | v | 76 |
| 8 | g | 67 | 8 | w | 77 |
| 9 | h | 68 | 9 | x | 78 |
| 10 | i | 69 | 10 | y | 79 |
| 11 | j | 6A | 11 | z | 7A |
| 12 | k | 6B | 12 | { | 7B |
| 13 | l | 6C | 13 | `\|` | 7C |
| 14 | m | 6D | 14 | } | 7D |
| 15 | n | 6E | 15 | ~ | 7E |
| 16 | o | 6F | 16 | DEL | 7F |

*Notas de lectura:* en el eje X, la fila `15` del bloque de grupos imprime `5D` en la segunda columna de código (la misma cifra que la fila `14`), aunque la tecla es `^` y la secuencia hexadecimal exigiría `5E`; se conserva `5D` como impreso y se advierte de la probable errata. En el eje X, la tecla `O` de la fila `16` (grupo `32`) es la letra `O`, no el dígito `0`; la barra invertida de la fila `13` se muestra como `` `\` ``. En el eje Y, la fila del punto `1` no lleva tecla impresa (el código `60` corresponde a la comilla grave); la tecla del punto `13` es la letra `l` (impresa como un trazo vertical fácil de confundir con `1`, identificada por la secuencia `a`–`o` y el código `6C`). En el eje Y, la fila del grupo `15` lleva `~` (código `7E`) y la del grupo `16`, `DEL` (código `7F`). La barra vertical del grupo `13` se escribe `\|` en la tabla.

## Página 91 (PDF 91) — Página impresa 90

![Escaneo de la página impresa 90](imagenes/Manual_usuario/pagina-091.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 90

### Apéndice 17. Juego de repuestos y herramientas (ПРИЛОЖЕНИЕ 17. КОМПЛЕКТ ЗИП)

*Tabla del conjunto de repuestos y herramientas (ZIP). Columnas: número, código, denominación, cantidad en el embalaje y observaciones.*

| N.º (Ном.) | Código (Шифр) | Denominación (Наименование) | Cantidad en el embalaje (Кол-во в упаковке) | Observaciones (Примечания) |
|---|---|---|---|---|
| 1 | | **Conectores (Разъемы)** | | |
| 1.1 | РП15-23-ШВК | | 2(1) | La cantidad entre paréntesis se da para la variante paralela. Para la conexión del dispositivo de impresión (ПУ) y de la computadora (ЭВМ) (Количество в скобках дается для параллельного варианта. Для подключения ПУ и ЭВМ) |
| 1.2 | РП15-50-ШВК | | 0(1) | Para la conexión de la computadora (ЭВМ) en la variante paralela (Для подключения ЭВМ в паралл. варианте) |
| 2. | | **Fusibles (Предохранители)** | | |
| 2.1 | 9П2Т-1-2А | | 1 | |
| 3. | | **Accesorios (Принадлежности)** | | |
| 3.1 | | Adaptador (tapón) para la comprobación autónoma de la IRPS (Заглушка для автономной проверки ИРПС) | 1(0) | |
| 3.2 | | Adaptador (tapón) para la comprobación autónoma de la IRPR (Заглушка для автономной проверки ИРПР) | 0(1) | |

*Notas de lectura:* las filas `1`, `2.` y `3.` son rúbricas de categoría sin código, cantidad ni observaciones, con el nombre en negrita y subrayado en el original; se transcriben como encabezados de grupo. En la fila `2.1` el código es `9П2Т-1-2А` (la primera cifra es un `9`, la segunda letra una `П` cirílica; la última es una `А` cirílica). Las cantidades entre paréntesis se conservan tal como se imprimen (`2(1)`, `0(1)`, `1(0)`, `0(1)`). En la observación de `1.2` el original abrevia «паралл. варианте».

## Página 92 (PDF 92) — Página impresa 91

![Escaneo de la página impresa 91](imagenes/Manual_usuario/pagina-092.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 91

### Apéndice 18. Certificado de embalaje del videoterminal (ПРИЛОЖЕНИЕ 18. СВИДЕТЕЛЬСТВО ОБ УПАКОВКЕ ВИДЕОТЕРМИНАЛА)

*Formulario (en blanco):*

**Certificado de embalaje del videoterminal (Свидетельство об упаковке видеотерминала).**

Videoterminal alfanumérico SM 7213.01 (Алфавитно-цифровой видеотерминал СМ 7213.01)

- **Número de serie (Серийный номер):** ____________________
- Embalado en la Empresa de Producción de Medios de Técnica de Computación (ЭМКО), de conformidad con los requisitos de la documentación de proyecto del videoterminal (Упаковано в Производственном предприятии средств вычислительной техники (ЭМКО) в соответствии с требованиями проектной документации видеотерминала).
- **Fecha de embalaje (Дата упаковки):** ____________________
- **Responsable del embalaje (Ответственный за упаковку):** ____________________ · **Sello (Печать)**
- **Tras el embalaje, el artículo fue recibido por (После упаковки изделия было принято):** ____________________ (quién: кем)

**Nota (Примечание).** Este formulario es cumplimentado por la empresa que realiza el embalaje del videoterminal (Эта форма заполняется предприятием, выполняющим упаковку видеотерминала).

*Notas de lectura:* el formulario está en blanco en el original; las líneas de puntos se representan con guiones bajos. El título del formulario lleva punto final (`видеотерминала.`). La abreviatura de la empresa que embala se imprime `(ЭМКО)`. El formulario no lleva tabla impresa: se reproduce como texto con campos, a diferencia de los formularios en cuadrícula de las páginas anteriores.

## Página 93 (PDF 93) — Página impresa 92

![Escaneo de la página impresa 92](imagenes/Manual_usuario/pagina-093.png)

*Encabezado:* `СМ 7213.01.РЭ` · *Folio:* 92

### Apéndice 19. Elementos de interconexión y control del videoterminal (ПРИЛОЖЕНИЕ 19. ЭЛЕМЕНТЫ ВЗАИМОСВЯЗИ И УПРАВЛЕНИЯ ВИДЕОТЕРМИНАЛА)

*Descripción del diagrama (la figura se reproduce en el escaneo).* Dentro de un marco rectangular se representa el videoterminal de perfil: el monitor sobre la unidad base, con el cable de alimentación terminado en un enchufe circular de tres patas. Los números `1`–`12` señalan los órganos y elementos de conexión y ajuste:

- **1** — conector situado en el lado izquierdo de la unidad base, para la comunicación con la computadora.
- **2** — conector situado en el lado izquierdo de la unidad base, para el dispositivo de impresión.
- **3** — mazo de cables que baja del panel del monitor hasta la unidad base.
- **4** — cable de alimentación de la red, que sale de la parte inferior derecha de la unidad base y termina en el enchufe; en el enchufe se rotulan las tres patas: `ЗЕМЛЯ` (arriba), `220В` (izquierda) y `0В` (derecha).
- **5** — fusible de red, en el lado derecho de la unidad base.
- **6** — interruptor de alimentación de la red, encima del fusible.
- **7**–**10** — cuatro ajustes en el lado derecho del monitor, apilados de abajo arriba: `7` (inferior), `8`, `9` y `10` (superior).
- **11** — potenciómetro de brillo, en la zona izquierda de la pantalla.
- **12** — ajuste de tensión, en la parte central de la unidad base.

*Leyenda impresa (con traducción):*

1. Conector para la comunicación con la computadora (ЭВМ) (1- РАЗЪЁМ ДЛЯ СВЯЗИ С ЭВМ).
2. Conector para el dispositivo de impresión (2- РАЗЪЁМ ДЛЯ ПЕЧАТАЮЩЕГО УСТРОЙСТВА).
3. Mazo de cables del panel del monitor (3- ЖГУТ ПАНЕЛИ МОНИТОР).
4. Cable de alimentación de la red con enchufe (4- КАБЕЛЬ ПИТАНИЯ ОТ СЕТИ С ВИЛКОЙ).
5. Fusible de red (5- ПРЕДОХРАНИТЕЛЬ СЕТИ).
6. Interruptor de alimentación de la red (6- ПЕРЕКЛЮЧАТЕЛЬ ПИТАНИЯ ОТ СЕТИ).
7. Ajuste de la magnitud del cuadro (7- НАСТРОЙКА ВЕЛИЧИНЫ КАДРА).
8. Ajuste de la linealidad vertical (8- НАСТРОЙКА ВЕРТИКАЛЬНОЙ ЛИНЕЙНОСТИ).
9. Ajuste de la frecuencia de cuadro (9- НАСТРОЙКА КАДРОВОЙ ЧАСТОТЫ).
10. Ajuste de la frecuencia de línea (10- НАСТРОЙКА СТРОЧНОЙ ЧАСТОТЫ).
11. Potenciómetro de brillo (11- ПОТЕНЦИОМЕТР ЯРКОСТИ).
12. Ajuste de la tensión +5 V (12- НАСТРОЙКА НАПРЯЖЕНИЯ +5В).

*Notas de lectura:* esta página es la única del manual, junto con la siguiente, que lleva el encabezado `СМ 7213.01.РЭ` en lugar de `CID 7205.M1 РЭ`. En el enchufe, la pata derecha se rotula `0В` (cero y `В` cirílica, es decir, 0 V); la izquierda, `220В`. La leyenda numera los elementos con cifra seguida de guion (`1-`, `2-`, …); el diagrama usa los mismos números sin guion. El elemento `11` se señala con una línea que llega hasta un pequeño círculo en la pantalla, y el `12`, con otra línea hasta un círculo en la base.

## Página 94 (PDF 94) — Página impresa 93

![Escaneo de la página impresa 93](imagenes/Manual_usuario/pagina-094.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 93

### Apéndice 20. Pruebas de recepción y entrega (ПРИЛОЖЕНИЕ 20. ПРИЕМО-СДАТОЧНЫЕ ИСПЫТАНИЯ)

*Tabla de requisitos y métodos de las pruebas de recepción y entrega. Bajo el encabezado, el original imprime una fila con los números de columna `1`, `2`, `3`.*

| N.º de orden (№ п/п) | Lista de requisitos (Перечень требований) | Metodología de las pruebas de recepción y entrega (Методика приемо-сдаточных испытаний) |
|---:|---|---:|
| 1 | Verificación de la integridad y la composición del dispositivo conforme a los requisitos del contrato (Проверка комплектности и состава устройства на соответствия требованиям контракта) | 1 |
| 2 | Verificación del local conforme a los requisitos de las condiciones de explotación (Проверка помещения на соответствие требованиям условий эксплуатации) | 2 |
| 3 | Verificación del videoterminal para comprobar la ausencia de daños durante el transporte, así como la calidad y el color del recubrimiento y el aspecto exterior (Проверка видеотерминала на отсутствие повреждений при транспортировке а также качества и цвета покрытия и внешнего вида) | 3 |
| 4 | Verificación del sistema de alimentación eléctrica (Проверка системы электропитания) | 4 |
| 5 | Verificación de la protección del personal de servicio conforme a los requisitos de seguridad (Проверка защиты обслуживающего персонала в соответствии с требованиями безопасности) | 5 |
| 6 | Verificación de la calidad de la puesta a tierra (Проверка качества заземления) | 6 |
| 7 | Verificación de la inmunidad a interferencias al conectar y desconectar otros dispositivos (Проверка помехозащищенности при включении и отключении других устройств) | 7 |
| 8 | Verificación de la superficie útil de la pantalla (Проверка полезной площади экрана) | 8 |
| 9 | Verificación de la cantidad de líneas, de caracteres en la línea y en la pantalla (Проверка количества строк, знаков в строке и на экране) | 9 |
| 10 | Verificación de las distorsiones geométricas y de la no linealidad (Проверка геометрических искажений и нелинейности) | 10<br>11 |
| 11 | Verificación del juego de caracteres y de la codificación de los signos (Проверка набора символов и кодирования знаков) | 12 |
| 12 | Verificación de las teclas (Проверка клавиш) | 13 |
| 13 | Verificación de la imagen del cursor alfanumérico en la pantalla (Проверка изображения алфавитно-цифрового курсора на экране) | 14 |

*Notas de lectura:* la fila `10` lleva dos números de método (`10` y `11`, uno sobre otro) en la columna `3`, correspondientes a los dos aspectos que enumera el requisito (distorsiones geométricas y no linealidad). El método de la fila `9` está muy desvaído en el original y se restituye como `9` por la serie `1`–`14`. En el requisito `1` el original escribe `на соответствия` (por «на соответствие»); se conserva la lectura y se traduce por «conforme a». El requisito `3` no lleva coma antes de `а также`; se mantiene la puntuación original.

## Página 95 (PDF 95) — Página impresa 94

![Escaneo de la página impresa 94](imagenes/Manual_usuario/pagina-095.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 94

### Apéndice 20 (continuación). Pruebas de recepción y entrega (ПРИЛОЖЕНИЕ 20, продолжение)

*Continuación de la tabla de requisitos y métodos. Se repiten los números de columna `1`, `2`, `3`; la columna `3` contiene el número de la metodología de comprobación (páginas 15–20).*

| N.º de orden (№ п/п) | Lista de requisitos (Перечень требований) | Metodología de las pruebas de recepción y entrega (Методика приемо-сдаточных испытаний) |
|---:|---|---:|
| 14 | Verificación de los modos de trabajo (Проверка режимов работы) | 15 |
| 15 | Verificación del funcionamiento de la interfaz del dispositivo con la computadora (Проверка работы интерфейса устройства с ЭВМ) | 16 |
| 16 | Verificación del funcionamiento de la interfaz paralela del dispositivo con el dispositivo de impresión (Проверка работы параллельного интерфейса устройства с печатающим устройством) | 17 |
| 17 | Verificación del tiempo de disponibilidad del dispositivo tras la conexión de la alimentación (Проверка времени готовности устройства после подключения питания) | 18 |
| 18 | Verificación de las funciones del dispositivo (Проверка функций устройства) | 19 |
| 19 | Verificación del formato de la imagen gráfica (Проверка формата графического изображения) | 20 |
| 20 | Verificación de la imagen del cursor gráfico en la pantalla (Проверка изображения графического курсора на экране) | 20 |
| 21 | Verificación de la posibilidad de superponer la información alfanumérica y la gráfica en la pantalla (Проверка возможности наложения алфавитно-цифровой и графической информации на экране) | 20 |

*Notas de lectura:* las filas `15` y `16` parten palabras al final de línea con guion (`устройс-тва`, `ин-терфейса`); se unen en la transcripción. Las filas `19`–`21` remiten todas a la metodología `20`. En la fila `21` el original escribe `алфавитно-цифровой` sin la segunda `и` que aparece en `алфавитно-цифрового` en otras páginas; se conserva.

## Página 96 (PDF 96) — Página impresa 95

![Escaneo de la página impresa 95](imagenes/Manual_usuario/pagina-096.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 95

### Métodos de comprobación (МЕТОДЫ ПРОВЕРКИ)

*Título centrado. A continuación se numeran los métodos del `1` al `10` (continúa en la página siguiente).*

1. La integridad del conjunto se comprueba según el punto 3 del presente documento y por cotejo con el dispositivo presentado a las pruebas (Комплектность проверяется по пункту 3 настоящего документа и сличением с ним представленного на испытания устройства).

2. La comprobación correspondiente se realiza mediante termómetro, barómetro e hidrómetro para medir la temperatura, la presión y la humedad del medio ambiente (Соответствующая проверка осуществляется с помощью термометра барометра и гидрометра для измерения температуры, давления и влажности окружающей среды).

3. La comprobación correspondiente se realiza por inspección visual del dispositivo y su comparación con la muestra de control (Соответствующая проверка осуществляется внешним осмотром устройства и его сравнением с контрольным образцом).

4. La comprobación correspondiente se realiza mediante voltímetro y frecuencímetro para medir los parámetros de la red eléctrica industrial a la que está conectado el dispositivo (Соответствующая проверка осуществляется с помощью вольтметра, частотометра для измерения параметров промышленной электрической сети, к которой подключено устройство).

5. La comprobación correspondiente se realiza por inspección visual, comparación con la muestra de control y verificación de la puesta a tierra de la toma de corriente conforme a la norma ST SEV 3743-82 (Соответствующая проверка производится внешним осмотром, сравнением с контрольным образцом и проверкой заземления розетки по СТ СЭВ 3743-82).

6. La verificación de la calidad de la puesta a tierra se realiza por inspección visual y medición de la resistencia entre la pata de puesta a tierra del enchufe del cable de red y las partes metálicas exteriores del monitor y del bloque de control del dispositivo ensayado, mediante óhmetro (Проверка качества заземления осуществляется внешним осмотром и измерением сопротивления между заземляющим штырем вилки сетевого кабеля и наружными металлическими частями монитора и блока управления испытываемого устройства с помощью омметра).

7. La comprobación correspondiente se lleva a cabo durante el funcionamiento del dispositivo como parte de una computadora o de un complejo. El proceso de comprobación se realiza durante el funcionamiento del dispositivo según la metodología 15, conectando y desconectando dispositivos que no participan en el funcionamiento del sistema, así como conectando y desconectando el equipo de servicio y la iluminación. La conexión y desconexión de cada objeto se realiza no menos de 5 veces (Соответствующая проверка проводится при работе устройства в составе ЭВМ или комплексов. Процесс проверки осуществляется во время работы устройства по методике 15 путем включения и отключения устройств не участвующих в работе системы, и включением и отключением сервисного оборудования и освещения. Включение и отключение каждого объекта производится не менее 5 раз).

8. Para esta comprobación, la pantalla se llena completamente con la letra «Е» según la metodología 15 (de la subrutina 2). Las dimensiones de la imagen en la pantalla se miden con una cinta métrica flexible (Для данной проверки экран заполняется полностью буквой "Е" по методике 15 (подпрограммы 2). Размеры изображения на экране измеряются гибкой мерной лентой).

9. La comprobación correspondiente se realiza durante la comprobación anterior, contando el número de caracteres en una línea y el número de líneas en la pantalla. El número de caracteres en la pantalla se determina multiplicando el número de caracteres de una línea por el número de líneas de la pantalla (Соответствующая проверка осуществляется во время предыдущей проверки, с подсчитыванием количества знаков в одной строке и количества строк на экране. Количество знаков на экране определяется умножением величины количества знаков в одной строке на количество строк на экране).

10. La presente comprobación debe realizarse del modo siguiente:
Todas las filas y columnas de posiciones de carácter de la pantalla se llenan con secuencias repetidas de las cifras «0123456789» (Данная проверка должна выполняться следующим образом: Все строки и столбцы знакомест на экране заполняются повторяющимися последовательностями цифр "0123456789").

*Notas de lectura:* en el punto 2 el original imprime `гидрометра` (por «гигрометра») y escribe `термометра барометра` sin coma; se conservan ambas particularidades. En el punto 4 se imprime `частотометра`. El punto 8 entrecomilla la letra `"Е"` con comillas rectas; en la traducción se usan comillas angulares. El punto 10 introduce el párrafo final con sangría. En el punto 8 el original usa `подпрограммы 2` (genitivo de `подпрограмма`), traducido por «de la subrutina 2» conforme al glosario.

## Página 97 (PDF 97) — Página impresa 96

![Escaneo de la página impresa 96](imagenes/Manual_usuario/pagina-097.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 96

### Métodos de comprobación (continuación) (МЕТОДЫ ПРОВЕРКИ, продолжение)

*Sin título impreso. Prosigue el punto 10 con tres párrafos y continúa con los puntos 11–15.*

*[Continuación del punto 10]*

Para comprobar las distorsiones geométricas se miden las diagonales de la imagen. La relación entre la diferencia de las dimensiones de las diagonales y su valor medio no debe superar los valores admisibles de distorsión geométrica (Для проверки геометрических искажений измеряются диагонали изображения. Отношение разности размеров диагоналей к среднему значению их размеров не должно превышать значения, допустимого геометрического искажения).

Para comprobar las distorsiones geométricas en los bordes de la imagen se utilizan plantillas sobre base transparente que tienen tres líneas horizontales. La plantilla se coloca de modo que la línea central una los ángulos adyacentes a un mismo lado. Las distorsiones geométricas se consideran dentro de la norma si ningún elemento sale de las marcas extremas (Для проверки геометрических искажений по краям изображения используются шаблоны на прозрачной основе, имеющие три горизонтальные линии. Шаблон устанавливается так, чтобы центральная линия соединяла углы, примыкающие к одной стороне. Геометрические искажения считаются в пределах нормы, если ни один элемент не выходит за пределы крайних рисок).

Las dimensiones de las plantillas para medir las distorsiones geométricas y el modo de instalarlas deben corresponder al apéndice 22 (Размеры шаблонов для измерения геометрических искажений и способ их установки должны соответствовать приложению 22).

11. La comprobación de la no linealidad se realiza con plantillas hechas de material transparente, sobre las que se han trazado marcas: una de montaje y dos de control (véase el apéndice 22). Para esta comprobación se coloca en la línea un grupo de símbolos sucesivos de modo que el primer y el último símbolo sean iguales. La plantilla de comprobación de la linealidad horizontal se aplica a la pantalla de modo que la marca de montaje quede superpuesta a uno de los puntos de carácter del primer símbolo del grupo, y ese mismo punto del símbolo desplazado 10 intervalos a la derecha debe quedar entre las dos marcas de control (véase el apéndice 22).

Las mediciones se realizan en la parte de la pantalla donde haya mayores distorsiones (Измерения производятся в той части экрана, где имеются наибольшие искажения).

12. La presente comprobación se realiza conforme al punto 15, comparando con las tablas de códigos KOI-7 N0, KOI-7 N1, KOI-7 N2 y con las tablas del juego especial de signos y símbolos gráficos (apéndices 1, 2, 3 y 11) durante la ejecución del programa de control (Данная проверка выполняется в соответствии с пунктом 15, производя сравнения с таблицами кодов КОИ 7-НО, КОИ 7-Н1, КОИ7-Н2 и таблицами специального набора знаков графических символов (приложения 1, 2, 3 и 11) при прогоне контрольной программы).

13. La comprobación correspondiente se realiza visualmente, comparando la correspondencia de la disposición de las teclas con los apéndices 6 u 8. El funcionamiento de las teclas se comprueba durante la verificación del punto 15 (subrutinas 17 y 18) (Соответствующая проверка выполняется визуально, сравнивая соответствие расположения клавиш с приложениями 6 или 8. Функционирование клавиш проверяется при проверке пункта 15 (подпрограммы 17 и 18)).

14. La presente comprobación se realiza visualmente. Tras el encendido de la alimentación del dispositivo se comprueban las características del cursor alfanumérico (Данная проверка осуществляется визуально. После включения питания для устройства проверяются характеристики алфавитно-цифрового курсора).

15. La presente comprobación se cumple al conectar el artículo a los sistemas de computación SM3, SM4, SM1300 y SM1600, así como al dispositivo de impresión (Данная проверка выполняется при подключении изделия к вычислительной системе СМ3, СМ4, СМ1300 и СМ1600, а также к печатающему устройству).

Tras aplicar la alimentación al artículo se realiza una ejecución única del programa de prueba (После подачи питания изделию выполняется однократный прогон тестовой программы).

La comprobación de la simulación de trabajo autónomo se realiza en el dispositivo desconectado de la computadora con el tapón de interfaz instalado. Durante la comprobación, la información se introduce en el teclado. Esta información debe reflejarse en la pantalla (Проверка имитации автономной работы выполняется на отключенном от ЭВМ устройстве с установленной заглушкой интерфейса. При проверке информация набирается на клавиатуре. Эта информация должна отразиться на экране).

*Notas de lectura:* en el punto 12 el original imprime las designaciones de las tablas como `КОИ 7-НО`, `КОИ 7-Н1` y `КОИ7-Н2`, con espacio irregular y sin guion en la última; se conservan en la nota y se normalizan a `KOI-7 N0`, `KOI-7 N1`, `KOI-7 N2` en la traducción. En el punto 13 el original remite a los «приложениями 6 или 8»; como los apéndices 6 y 7 son las disposiciones de teclado y el 8 es la tabla de señales, se conserva `8` como impreso y se advierte que probablemente sea errata por `7`. El punto 14 termina sin punto final. En el punto 15 los nombres de los sistemas se imprimen como `СМ3`, `СМ4`, `СМ1300` y `СМ1600` (sin espacio); se conservan en la nota. En el punto 13 el original usa `подпрограммы 17 и 18` (genitivo de `подпрограмма`), traducido por «subrutinas 17 y 18» conforme al glosario.

## Página 98 (PDF 98) — Página impresa 97

![Escaneo de la página impresa 97](imagenes/Manual_usuario/pagina-098.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 97

### Métodos de comprobación (continuación) (МЕТОДЫ ПРОВЕРКИ, продолжение)

*Sin título impreso. Continúa la numeración con los puntos 16–20 y comienza la descripción del punto 20.*

16. La presente comprobación se realiza según el método indicado en el p. 15. Para ello, el dispositivo se conecta a una de las interfaces (serie C2 o IRPS, o bien paralela IRPR) y se comprueba la capacidad de funcionamiento del dispositivo en transmisión y recepción (para la variante con interfaz serie, la comprobación se realiza a una velocidad de 9600 bit/s o a otra, a elección del usuario. La elección de velocidades se efectúa estableciendo el puente correspondiente en el bloque lógico CID 7205.M1 BL). En la ejecución del artículo con interfaces serie, se comprueban ambas interfaces (Данная проверка выполняется по способу, указанному в п.15. При этом устройство присоединяется к одному из интерфейсов (последовательному С2 или ИРПС или же параллельному ИРПР) и проверяется работоспособность устройства при передаче и приеме (для варианта с последовательным интерфейсом проверка выполняется при скорости 9600 бит/с или с другой, по выбору пользователя. Выбор скоростей осуществляется посредством установления соответствующей перемычки в логическом блоке CID 7205.M1 BL). При исполнении изделия с последовательными интерфейсами, проверяются оба интерфейса).

17. La presente comprobación se realiza durante la ejecución de la comprobación según el p. 15 (Данная проверка осуществляется во время выполнения проверки по п.15).

18. La presente comprobación se realiza con un cronómetro. Tras el encendido de la alimentación se comprueba el tiempo de suministro de la alimentación desde la conexión hasta la aparición del cursor en la pantalla (Данная проверка проводится с помощью хронометра. После включения питания проверяется время подачи питания от включения до появления курсора на экране).

19. La presente comprobación se lleva a cabo al ejecutar el p. 15 (Данная проверка происходит при выполнении п.15).

20. La comprobación según los pp. 19, 20 y 21 se realiza del modo siguiente (Проверка по п.п. 19, 20 и 21 осуществляется следующим образом):

La comprobación se realiza de forma autónoma, empleando el tapón de interfaz (según la variante); se enciende el dispositivo y se llena la primera línea con ocho grupos de los siguientes símbolos numéricos: «1234567890». A partir de la segunda línea y en la sexta posición, se introducen verticalmente los siguientes símbolos: «12345678901234567890123», que deben disponerse hasta la última línea. Deben aparecer 80 símbolos numéricos en horizontal y 23 en vertical. Durante las comprobaciones posteriores, la imagen de estos símbolos debe conservarse (Проверка осуществляется автономно, применяя заглушку интерфейса (в зависимости от варианта); включается устройство и заполняется первая строка с восемью группами следующих цифровых символов: "1234567890". Начиная со второй строки и на шестой позиции ввести по вертикали следующие символы: "12345678901234567890123", которые должны располагаться до последней строки. Должны быть изображены 80 цифровых символов по горизонтали и 23 по вертикали. В процессе дальнейших проверок изображение этих символов должно сохраняться).

La entrada en el modo gráfico es la siguiente (Вход в графический режим следующий):
Pulsar simultáneamente las teclas «УС» y «Р» (CTRL P). Pulsar la tecla ПРОБЕЛ (SP). Pulsar simultáneamente las teclas СПС 2 (SHIFT 2); y después pulsar las teclas СПС 3 (SHIFT 3) (Одновременно нажать клавиши "УС" и "Р" (CTRL P). Нажать клавишу ПРОБЕЛ (SP). Одновременно нажать клавиши СПС 2 (SHIFT 2); и потом нажать клавиши СПС 3 (SHIFT 3)).

En la pantalla debe aparecer un raster iluminado de la imagen gráfica, situado entre la segunda y la penúltima líneas de información del videoterminal. La anchura del raster debe comenzar en la séptima posición de carácter y terminar en la última posición de carácter de la pantalla (símbolo «0») (На экране должен появиться засвеченный растр графического изображения, который расположен между второй и предпоследней информационными строками видеотерминала. Ширина растра должна начинаться с седьмого знакоместа, а заканчиваться на последнем знакоместе экрана (символ "0")).

La suma de la cantidad de puntos fuera de la imagen gráfica es igual a 48; restándolos de 560 (que constituyen la cantidad total de puntos de la línea), se obtienen 512 puntos de la imagen gráfica en horizontal. En vertical, la imagen gráfica ocupa 21 líneas más 4 líneas; de donde resultan 256 líneas (256 puntos de imagen) (Сумма количество точек вне графического изображения равно 48, вычитая их от 560, (которые составляют всего количество точек строки), получается 512 точек графического изображения по горизонтали. По вертикали, графического изображения занимает 21 строк плюс 4 линии; откуда получаются 256 линий (256 точек изображения)).

*Notas de lectura:* en el punto 16 se imprime `CID 7205.M1 BL` con letras latinas `BL`, tal como en otras páginas; en el punto 17 la última palabra de la primera línea está parcialmente borrada (`проверки`), se restituye por contexto. El punto 20 se remite a sí mismo («по п.п. 19, 20 и 21»), tal como se imprime. En el último párrafo el original tiene construcciones irregulares (`Сумма количество … равно`, `вычитая их от 560`, `графического изображения занимает 21 строк`); se traducen por su sentido y se conservan en la nota. Las comillas del original son rectas (`"..."`); en la traducción se emplean comillas angulares.

## Página 99 (PDF 99) — Página impresa 98

![Escaneo de la página impresa 98](imagenes/Manual_usuario/pagina-099.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 98

### Métodos de comprobación (continuación y final) (МЕТОДЫ ПРОВЕРКИ, продолжение)

*Sin título impreso. Continúa y concluye el punto 20.*

La información alfanumérica tecleada anteriormente debe conservarse (Ранее набранная алфавитно-цифровая информация должна сохраняться).

Introducir sucesivamente los símbolos siguientes: «0», «@», «Ю», «П» *(en el original, el segundo y el tercer símbolo están degradados y parecen «е» y un signo compacto; se restituyen por los códigos de comando `30`, `40`, `60` y `70`)*. El marcador debe situarse en la esquina inferior izquierda del raster gráfico. Pulsar simultáneamente las teclas СПС 6. Al principio de la pantalla debe aparecer un punto oscuro de la imagen (Последовательно ввести следующие символы "0", "@", "Ю", "П". Маркер должен установиться в левом нижнем углу графического растра. Одновременно нажать клавиши СПС 6. В начале экрана должна появиться темная точка изображения).

Introducir los comandos de desplazamiento por los ejes de coordenadas conforme al apéndice 19. En la pantalla deben aparecer líneas de acuerdo con la introducción de los comandos. Al introducir una señal de comando debe observarse el desplazamiento en un punto del raster. Las líneas deben ser oscuras sobre fondo claro (Ввести команды перемещений по осям координат согласно приложении 19. На экране должны появиться линии в соответствие с вводом команд. При вводе одного сигнала команда должно наблюдаться перемещение на одну точку растра. Линии должны быть темными на светлом фоне).

Pulsar simultáneamente las teclas СПС 3. Las líneas deben ser claras sobre fondo oscuro (Одновременно нажать клавиши СПС 3. Линии должны быть светлыми на темном фоне).

Pulsar simultáneamente las teclas СПС 1. La imagen debe desaparecer. Pulsar la tecla ПРОБЕЛ. La imagen debe aparecer (Одновременно нажать клавиши СПС 1. Изображение должно исчезнуть. Нажать клавишу ПРОБЕЛ. Изображение должно появиться).

Introducir sucesivamente los símbolos «0», «@», «Ю», «П» *(misma restitución que arriba)*. El cursor debe situarse en la posición inicial. Pulsar simultáneamente las teclas СПС 7. El punto claro marcado por el marcador al principio de la pantalla debe apagarse. Pulsar la tecla УС J (CTRL J) para salir del modo gráfico (Последовательно ввести символы "0", "@", "Ю", "П". Курсор должен установиться в начальную позицию. Одновременно нажать клавиши СПС 7. Светлая точка обозначенная маркером в начале экрана, должна погаснуть. Нажать клавишу УС J (CTRL J), для выхода из графического режима).

Pulsar varias teclas de símbolos alfanuméricos. En la pantalla debe aparecer su imagen (Нажать несколько клавиш алфавитно-цифровых символов. На экране должно появиться их изображение).

Con ayuda de las teclas УС y СБРОС (CTRL y RESET), borrar el contenido de la pantalla. La parte gráfica de la imagen debe conservarse (С помощью клавишей УС и СБРОС (CTRL и RESET) стереть содержимое экрана. Графическая часть изображения должна сохраняться).

*Notas de lectura:* en el original, las secuencias de símbolos que posicionan el marcador en la esquina inferior izquierda aparecen como `"0", "@", "Ю", "П"` (la `@` degradada semeja una «е» y la `Ю` es un signo compacto oscuro). La restitución se apoya en los códigos del apéndice 16: `30` = punto 1 del eje X, `40` = grupo 1 del eje X, `60` = punto 1 del eje Y y `70` = grupo 1 del eje Y (en KOI-7, `@`, `Ю`, `П`); encaja con la esquina inferior izquierda del raster. Se marca como restitución en la traducción y se documenta. El original remite para los comandos de desplazamiento al «приложении 19» (con «и» final, sic), aunque los comandos de desplazamiento están en el apéndice 15 y el 19 es el de elementos de interconexión; se conserva `19` como impreso. En «в соответствие с вводом команд» el original escribe `соответствие` en lugar de `соответствии`; en «команда должно наблюдаться» concuerda `должно` con `команда`; en «Светлая точка обозначенная маркером…» falta la coma tras `точка`; en «С помощью клавишей» se emplea el instrumental plural `клавишей` en lugar de `клавиш`. Todas estas particularidades se conservan en la nota y el original entre paréntesis.

---

## Página 100 (PDF 100) — Página impresa 99

![Escaneo de la página impresa 99](imagenes/Manual_usuario/pagina-100.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 99

### Apéndice 21. Tabla de conexiones de los conectores del bucle cerrado (IRPS, C2 e IRPR) (ПРИЛОЖЕНИЕ 21. ТАБЛИЦА СОЕДИНЕНИЙ РАЗЪЕМОВ ЗАМКНУТОЙ ПЕТЛИ (ИРПС,С2 и ИРПР))

*El original no tiene forma de tabla con cuadrícula: es una lista de conexiones entre contactos para cada tipo de conector.*

**Conector del bucle cerrado IRPS (Разъем замкнутой петли ИРПС):**

1. Se cierran los contactos 5, 8 y 20 (Замыкаются контакты 5,8 и 20).
2. Se cierran los contactos 7 y 15 (Замыкаются контакты 7 и 15).
3. Se cierran los contactos 17 y 22 (Замыкаются контакты 17 и 22).
4. Se cierran los contactos 18 y 23 (Замыкаются контакты 18 и 23).

Utilización del conector de tipo РП15-23 ШВК (macho) (Употребление разъема типа РП15-23 ШВК (вилка)).

**Conector del bucle cerrado C2 (Разъем замкнутой петли С2):**

1. Cerrar los contactos 5, 8 y 20 (Замкнуть контакты 5,8 и 20).
2. Cerrar los contactos 2 y 3 (Замкнуть контакты 2 и 3.).

Utilizar el conector de tipo РП15-23 ШВК (macho) (Употреблять разъем типа РП15-23 ШВК (вилка)).

**Conector del bucle cerrado IRPR (Разъем замкнутой петли ИРПР):**

1. Cerrar los siguientes contactos (Замкнуть следующие контакты):
   - 10 con 20; 15 con 25 (10 с 20; 15 с 25)
   - 11 con 21; 16 con 26 (11 с 21; 16 с 26)
   - 12 con 22; 17 con 27 (12 с 22; 17 с 27)
   - 13 con 23 (13 с 23)
   - 14 con 24 (14 с 24)
2. Cerrar los contactos 9 y 19 (Замкнуть контакты 9 и 19).
3. Cerrar los contactos 4 y 30 (Замкнуть контакты 4 и 30).

Utilizar el conector de tipo РП15-50 ШВК (macho) (Употреблять разъем типа РП15-50 ШВК (вилка).).

*Notas de lectura:* en el encabezado del título, el original imprime `(ИРПС,С2 и ИРПР)` sin espacio tras la coma. En los puntos 1 de IRPS y C2, `5,8` aparece sin espacio tras la coma; en la traducción se separa con espacio (`5, 8`). Los códigos de conector se imprimen con espacio (`РП15-23 ШВК` y `РП15-50 ШВК`), a diferencia del apéndice 17, donde figuran como `РП15-23-ШВК` y `РП15-50-ШВК`. Tras la lista de IRPS se lee el sustantivo `Употребление` y la línea no termina en punto; tras la de C2 se lee el infinitivo `Употреблять`, sin punto final; la última línea sí termina en punto. El punto del punto 2 de C2 está dentro del enunciado (`2 и 3.`). En el original, los pares de contactos de IRPR se disponen en dos columnas (10–14 con 20–24 a la izquierda; 15–17 con 25–27 a la derecha); aquí se reproducen en filas que respetan ese emparejamiento. `Вилка` se traduce como «macho» y se conserva el original ruso en la cita.

---

## Página 101 (PDF 101) — Página impresa 100

![Escaneo de la página impresa 100](imagenes/Manual_usuario/pagina-101.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 100

### Apéndice 22. Plantillas para medir distorsiones en la pantalla (ПРИЛОЖЕНИЕ 22. ШАБЛОНЫ ДЛЯ ИЗМЕРЕНИЯ ИСКАЖЕНИЙ НА ЭКРАНЕ)

*Descripción de las figuras (las plantillas se reproducen en el escaneo; no se transcriben línea a línea).*

**A) Distorsiones geométricas (А) ГЕОМЕТРИЧЕСКИЕ ИСКАЖЕНИЯ**

- **Por horizontal (ПО ГОРИЗОНТАЛИ):** plantilla rectangular de trazo discontinuo, con cota superior de `270` y cota lateral izquierda de `20`. En el interior hay tres líneas horizontales discontinuas; a la derecha, dos cotas de `4` y `4` marcan las separaciones entre ellas.
- **Por vertical (ПО ВЕРТИКАЛИ):** plantilla rectangular discontinua de `200` de anchura (cota superior) y `20` de altura (cota lateral izquierda), con tres líneas horizontales discontinuas en el interior y cotas laterales derechas de `5,5` y `5,5`.

**Disposición de las plantillas (РАСПОЛОЖЕНИЕ ШАБЛОНОВ):**

- A la izquierda, las dos plantillas horizontales (superior e inferior) se superponen a un rectángulo vertical central que representa la pantalla.
- A la derecha, las dos plantillas verticales se sitúan a ambos lados (izquierda y derecha) y quedan unidas por líneas discontinuas horizontales arriba y abajo, que delimitan la zona central.

*Notas de lectura:* las cotas se imprimen como números sueltos, sin unidades: `270`, `20`, `4`, `4` en la plantilla horizontal; `200`, `20`, `5,5`, `5,5` en la vertical. El separador decimal es la coma. El trazado de las plantillas y de los rectángulos de disposición es discontinuo. Las letras de los apartados son cirílicas (`А)` y, en la página siguiente, `Б)`).

---

## Página 102 (PDF 102) — Página impresa 101

![Escaneo de la página impresa 101](imagenes/Manual_usuario/pagina-102.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 101

### Apéndice 22 (continuación). Plantillas para medir distorsiones en la pantalla (ПРИЛОЖЕНИЕ 22, продолжение)

*Sin título impreso; continúa el apéndice 22.*

**B) Distorsiones no lineales (Б) НЕЛИНЕЙНЫЕ ИСКАЖЕНИЯ**

- **Por horizontal (ПО ГОРИЗОНТАЛИ):** plantilla rectangular discontinua con marcas verticales discontinuas en su interior (una a la izquierda y dos a la derecha); debajo, línea de cota discontinua con los valores `30` y `6`.
- **Por vertical (ПО ВЕРТИКАЛИ):** plantilla rectangular discontinua estrecha y alta, con dos líneas horizontales discontinuas en la parte superior y una en la parte inferior; a la derecha, línea de cota discontinua con los valores `3` (entre las dos líneas superiores) y `14,5` (desde la segunda línea superior hasta la inferior).

**Disposición de las plantillas (РАСПОЛОЖЕНИЕ ШАБЛОНОВ):**

- **Por horizontal (ПО ГОРИЗОНТАЛИ):** plantilla rectangular discontinua; encima se imprime la fila de once símbolos `Р К М 4 7 2 В / + % Р`, y en el interior, en la parte inferior, una fila de once letras `Е`; entre ambas hay marcas verticales discontinuas.
- **Por vertical (ПО ВЕРТИКАЛИ):** plantilla rectangular discontinua estrecha y alta, con tres letras `Е` adosadas al borde derecho (arriba, en el centro y abajo) y marcas horizontales discontinuas en el interior.

*Notas de lectura:* sin título impreso. Las cifras (`30`, `6`, `3`, `14,5`) se imprimen sin unidades y con coma decimal. La fila superior de la disposición horizontal consta de once símbolos: letras cirílicas `Р`, `К`, `М`, `В`, `Р` y los signos `4`, `7`, `2`, `/`, `+`, `%`; la fila inferior tiene once `Е` (se transcriben como cirílicas, coherentes con el resto de la fila, aunque su forma es idéntica a la `E` latina). En la plantilla vertical de disposición hay tres `Е`.

---

## Página 103 (PDF 103) — Página impresa 102

![Escaneo de la página impresa 102](imagenes/Manual_usuario/pagina-103.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 102

### Apéndice 23. Metodología del mantenimiento técnico (ПРИЛОЖЕНИЕ 23. МЕТОДИКА ТЕХНИЧЕСКОГО ОБСЛУЖИВАНИЯ)

*Tabla de mantenimiento técnico. Bajo los encabezados, el original imprime una fila con los números de columna `1`–`6`. La columna 3 contiene los códigos `Е` y `П`, explicados en la nota.*

| Dispositivo (Устройство) | Tipo de mantenimiento (Вид обслуживания) | Periodicidad del mantenimiento técnico (Периодич. технич. обслуживания) | Documentación necesaria (Необходимая документация) | Herramientas y materiales utilizados (Используемые инструменты и материалы) | Metodología (Методика) |
|---|---|---|---|---|---|
| Videoterminal SM 7213.01 (Видеотерминал СМ 7213.01) | Inspección visual (Внешний осмотр) | `Е` | `-` | Pieza seca de tela (Сухой кусок ткани) | 12.7.1 |
| Videoterminal SM 7213.01 (Видеотерминал СМ 7213.01) | Realización de los programas de prueba (Выполнение тестовых программ) | `П` | Descripción de uso de los programas de prueba (Описание применения тестовых программ) | Soporte de los programas de prueba (Носитель Тестовых программ) | 12.7.5 |
| Videoterminal SM 7213.01 (Видеотерминал СМ 7213.01) | Limpieza de la parte interior del artículo (Очистка внутренней части изделия) | `П` | `-` | Pieza seca de tela, destornilladores (Сухой кусок ткани, отвертки) | 12.7.3 |

**Nota (Примечание):** `Е` — diariamente (Е — Ежедневно); `П` — cada 6 meses (П — Каждые 6 месяцев).

*Notas de lectura:* el encabezado de la columna 1, `Устройство`, está desvaído en su primera letra y se restituye por el contexto. El encabezado de la columna 3 aparece abreviado y partido en líneas: `Периодич. технич. обслуживания`. En la fila 2, el original escribe `Описание Применения тестовых программ` y `Носитель Тестовых программ`, con mayúsculas en `Применения` y `Тестовых`; una pequeña mota ante `тестовых` en el escaneo no se interpreta como signo. En la fila 3 se lee `отвертки` (sin `ё`). Los valores de la columna 6 (`12.7.1`, `12.7.5`, `12.7.3`) remiten a los apartados del §12.7 del manual. La nota final se imprime en dos líneas (`Е - Ежедневно` y `П - Каждые 6 месяцев`).

---

## Página 104 (PDF 104) — Página impresa 103

![Escaneo de la página impresa 103](imagenes/Manual_usuario/pagina-104.png)

*Encabezado:* `СМ 7213.01 РЭ` · *Folio:* 103

### Apéndice 24. Videoterminal alfanumérico. Esquema eléctrico de conexiones y disposición (ПРИЛОЖЕНИЕ 24. АЛЬФАВИТНО-ЦИФРОВОЙ ВИДЕОТЕРМИНАЛ. ЭЛЕКТРИЧЕСКАЯ СХЕМА СОЕДИНЕНИЙ И РАСПОЛОЖЕНИЙ)

*Descripción del esquema (la figura se reproduce en el escaneo).*

- **Alimentación (220В, 50/60Гц):** símbolo de toma de red en la parte superior izquierda; la línea desciende y entra, pasando por el círculo `1`, en el bloque lógico.
- **Monitor (МОНИТОР):** rectángulo superior central; desde un conector de su borde superior sale una línea que, pasando por el círculo `2`, llega a uno de los conectores superiores del bloque lógico.
- **Bloque lógico (ЛОГИЧЕСКИЙ БЛОК):** rectángulo inferior; recibe la alimentación por su parte superior izquierda y tiene en su borde superior tres conectores de entrada.
- **Dispositivo de impresión (ПЕЧАТАЮЩЕЕ УСТРОЙСТВО)** y **computadora (ЭВМ):** rectángulos verticales a la derecha (con los rótulos en vertical); cada uno enlaza mediante su línea con uno de los conectores superiores del bloque lógico (el dispositivo de impresión, con el central, y la computadora, con el derecho, en el dibujo).
- **Teclado (КЛАВИАТУРА):** rectángulo inferior; se une al bloque lógico mediante una línea vertical que baja desde un conector del borde inferior de este y pasa por el círculo `3`.

*Leyenda impresa (tabla inferior):*

| Posición (Позиция) | Denominación (Наименование) |
|---|---|
| 1 | Cable de la red de alimentación (КАБЕЛЬ СЕТИ ПИТАНИЯ) |
| 2 | Mazo de cables panel-monitor (ЖГУТ ПАНЕЛЬ - МОНИТОР) |
| 3 | Mazo de cables del teclado (ЖГУТ КЛАВИАТУРЫ) |

*Notas de lectura:* el encabezado de esta página y de la siguiente es `СМ 7213.01 РЭ` (sin punto entre `01` y `РЭ`, a diferencia del `СМ 7213.01.РЭ` de la página impresa 92). La tensión y la frecuencia se imprimen `220В` y `50/60Гц`, sin espacio entre la cifra y la unidad. Los rótulos de la leyenda van en mayúsculas y sin punto final; la fila 2 lleva espacios alrededor del guion (`ПАНЕЛЬ - МОНИТОР`). Las llamadas del esquema son números dentro de círculos (`1`, `2`, `3`).

---

## Página 105 (PDF 105) — Página impresa 104

![Escaneo de la página impresa 104](imagenes/Manual_usuario/pagina-105.png)

*Encabezado:* `СМ 7213.01 РЭ` · *Folio:* 104

### Apéndice 25. Bloque lógico. Esquema eléctrico de conexiones y acoplamiento (ПРИЛОЖЕНИЕ 25. ЛОГИЧЕСКИЙ БЛОК. ЭЛЕКТРИЧЕСКАЯ СХЕМА СОЕДИНЕНИЙ И ПОДКЛЮЧЕНИЙ)

*Descripción del esquema (la figura se reproduce en el escaneo).*

- **Bloque lógico (ЛОГИЧЕСКИЙ БЛОК, posición 1):** marco exterior de esquinas redondeadas, señalado con el círculo `1` en su parte superior izquierda. En el borde izquierdo inferior del marco se dibuja una pequeña lengüeta sin rótulo.
- **Bloque gráfico (Б.Э. ГРАФИЧЕСКИЙ) y bloque lógico (Б.Э. ЛОГИЧЕСКИЙ):** rectángulo interior situado en la parte izquierda del marco; el rótulo `Б.Э. ГРАФИЧЕСКИЙ` ocupa el centro y el rótulo `Б.Э. ЛОГИЧЕСКИЙ` aparece en la esquina superior izquierda, separado por una línea curva. En el lado derecho del rectángulo hay un conector de placa (doble barra vertical).
- **Fuente de alimentación (ИСТОЧНИК ПИТАНИЯ, posición 2):** zona de la parte superior derecha, delimitada por línea gruesa y señalada con el círculo `2`; a ella llega la alimentación `220В 50/60Гц` por la parte superior derecha, a través de un pequeño símbolo de conector. En el borde inferior de esta zona se dibuja el conector `X4`/`X5`, con los rótulos a la derecha del símbolo (`X4` arriba, `X5` abajo).
- **Rectángulo inferior derecho (sin rótulo):** desde `X5` baja una línea gruesa hasta un rectángulo situado en la parte inferior derecha, unido al bloque gráfico por el conector de placa y provisto en su borde derecho de los conectores `X7`, `X10` y `X15`. El original no rotula este rectángulo.
- **Mazo (ЖГУТ №3, posición 3):** línea gruesa de la parte inferior, marcada con el círculo `3`, que enlaza el bloque gráfico con el rectángulo inferior derecho y llega hasta `X15`.

*Leyenda impresa (tabla inferior):*

| Posición (Позиция) | Denominación (Наименование) |
|---|---|
| 1 | Bloque lógico (ЛОГИЧЕСКИЙ БЛОК) |
| 2 | Fuente de alimentación (ИСТОЧНИК ПИТАНИЯ) |
| 3 | Mazo n.º 3 (ЖГУТ №3) |

*Notas de lectura:* el encabezado es `СМ 7213.01 РЭ` (sin punto antes de `РЭ`). Las abreviaturas `Б.Э.` se conservan tal como se imprimen (con puntos); el original no las desarrolla. En la leyenda, la palabra `БЛОК` de la fila 1 está casi borrada y se restituye por el título y el contexto; la fila 3 usa el signo `№` (`ЖГУТ №3`). Las designaciones de conectores se imprimen como `X4`, `X5`, `X7`, `X10` y `X15`. El rectángulo inferior derecho no lleva rótulo en el original, por lo que se describe por su posición y sus conexiones sin atribuirle denominación.

---

## Página 106 (PDF 106) — Página impresa 105

![Escaneo de la página impresa 105](imagenes/Manual_usuario/pagina-106.png)

*Encabezado:* `CID 7205.M1 РЭ` · *Folio:* 105

### Hoja de registro de cambios (Лист регистрации изменений)

*Página final del manual.* El original solo lleva el folio, el encabezado y el título centrado «Лист регистрации изменений» (Hoja de registro de cambios). El formulario está en blanco: no se imprimió tabla ni cuadrícula de registro; únicamente se observan leves manchas dispersas del escaneo.

*Notas de lectura:* el título se imprime en minúsculas iniciales (`Лист регистрации изменений`), centrado bajo el encabezado. No hay más texto ni casillas en la página. Con esta página se completan las 106 páginas del original.

---

*(Fin de la traducción del manual: 106 páginas.)*

---

## Erratas y observaciones

*Notas del traductor ajenas al texto original.*

- **L1139 (PDF 39) — errata del original corregida en la traducción:** el original imprime «переменного тока» («corriente alterna»); por el contexto del puente rectificador y del condensador de filtro `СВ02` (220 µF/450 V) debe leerse «постоянного тока». La traducción dice «tensión de corriente continua de aproximadamente 315 V».
- **Rótulos de la fig. 8 (L1041–L1042):** se conservan las grafías impresas `мс`/`мкс`/`Гц` (marcadas con `[sic]` y explicadas en L1045), aunque en cuatro rótulos (`240 TH`, `288 TH`, `20 TH` y `24 TH`) las unidades están permutadas.
- **Grafías de comandos y códigos (conservadas):** `AP 2/K` y `AP2/L` (L366); `AP2` sin guion (L1291, L1482–L1505, L1522, L2262, L2282); `1B (AR2)*` (L1384, L1420, L1453); `1В` con `В` cirílica (L1291); `AP2-U` (L2140) frente a `AP-2 U` (L158), explicado en L2142.
- **Otras erratas y rarezas del original (conservadas y anotadas):** `неалфавитных команд` (nota L1460); `5D` por `5E` (L2680, nota L2706); apéndice 9 (notas L2402, L2420 y L2458); `гидрометра`, `термометра барометра` y `частотометра` (nota L2874); `выполнят` en §9.8 (PDF 55); `Транспортировки` como título del §11.2; `в течении` (L1972); `на соответствия` (L2804/L2818) y `в соответствие` (L2957); `согласно приложении 19` (L2957/L2969); `6 или 8` (L2900/L2910); grafías `КОИ 7-НО`, `КОИ 7-Н1`, `КОИ7-Н2` (L2898) y `КОИ-7-Н1/Н2/Н0` (L2566); punto 14 sin punto final (L2902) y fila 3 del apéndice 20 sin coma (L2806); `1 вместе с 1` (L2563) y `Передатчик активный` (L2565); `Инверсия отображение` (L409), `5X` (L2644), `6Y` (L2645), `УС и СБРОС` (L2967), `Светлая точка обозначенная` (L2963) y `с помощью клавишей` (L2967); `СН 74374` (L1081); `РП15-23 ШВК` (L2990) frente a `РП15-23-ШВК` (L2721); §13.2–§13.3 (`комплект … также запечатана`, `Информация о упаковке`); formularios en blanco (apéndice 18 y hoja de registro de cambios).
- **Discrepancias índice/cuerpo (conservadas):** L157/L2085 (plural/singular), L164/L2466, L172/L2761 (`настройки`/`управления`), L177–178 frente a L3092 y L3120, L113/L575 y L158/L2140 (`AP-2 U`/`AP2-U`).
- **Observaciones de transcripción:** las *Notas de lectura* de cada página recogen las demás particularidades del original (encabezados, celdas borrosas, símbolos, etc.).
