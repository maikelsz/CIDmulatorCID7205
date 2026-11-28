#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emu_cm7213.py - Emulador didactico de la videoterminal CID/SM-7213.

Modela la CPU Z80, la ROM del BIOS (2716_95.BIN), la RAM de 2 KB, la VRAM
de 24x80, el CRTC Intel 8275, el controlador de teclado 8279, la UART 8251
y la impresora, con el detalle suficiente para arrancar el firmware original,
mostrar texto, ejecutar secuencias ESC y volcar la pantalla a PNG usando el
generador de caracteres 2716_G.BIN.

El modelo no es cycle-exact: ejecuta el BIOS real y modela los puertos y las
interrupciones.  La pantalla se dibuja con celdas de 8x10 (variante latina,
60 Hz) o 8x12 (variante cirilica, 50 Hz); el glifo es de 8x8 y las lineas
restantes quedan en blanco, como en el hardware.

Uso:
    python emu_cm7213.py                 # demo headless + PNG
    python emu_cm7213.py --png salida.png
    python emu_gui.py                    # emulador con ventana

Requiere: pip install z80 pillow
"""
import os
import sys
import argparse

from z80 import Z80Machine
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROM_PATH = os.path.join(HERE, "2716_95.BIN")
CHARGEN_PATH = os.path.join(HERE, "2716_G.BIN")

# ---------------------------------------------------------------------------
# Direcciones y puertos
# ---------------------------------------------------------------------------
ROW_PTR        = 0x1000
UNUSED_1018    = 0x1018
VID_ROW_IDX    = 0x1019
XOFF_SENT      = 0x101A
KB_WR_PTR      = 0x101B
KB_RD_PTR      = 0x101D
UART_HIGHBIT   = 0x101F
CURSOR_ROW     = 0x1020
CURSOR_COL     = 0x1021
SCROLL_PENDING = 0x1022
ESC_PENDING    = 0x1023
CURSOR_TMP     = 0x1024
PAGE_MODE      = 0x1025
KEY_LATCH      = 0x1026
PRINT_FLAG     = 0x1027
ROW_DIRTY      = 0x1028
XOFF_RCVD      = 0x1029
AUX_MODE       = 0x102A
AUTO_PRINT     = 0x102B
PRINT_TARGET   = 0x102D
GRAPH_MODE     = 0x102E
LOCAL_MODE     = 0x102F
BLINK_TIMER    = 0x1030
BLINK_ENABLE   = 0x1031
PRINT_SCREEN   = 0x1032
KB_COUNT       = 0x1033
KB_BUF         = 0x1034
VRAM           = 0x1080
VRAM_END       = 0x1800
MAIN           = 0x00D3

CRTC_DATA, CRTC_CMD = 0x3C, 0x3D
UART_DATA, UART_CTRL = 0x5C, 0x5D
STATUS, PRN_DATA, IO_LATCH, VID_CTRL = 0x6C, 0x6D, 0x6E, 0x6F
KBD_DATA, KBD_CTRL, LOCAL_OUT = 0x74, 0x75, 0x7B

# Colores de fosforo para la GUI / render.
PHOSPHORS = {
    "green":  ((0, 255, 70),  (0, 18, 6)),
    "amber":  ((255, 176, 0), (20, 12, 0)),
    "white":  ((235, 235, 235), (8, 8, 8)),
    "blue":   ((120, 190, 255), (0, 6, 18)),
    "cyan":   ((0, 255, 255), (0, 10, 10)),
}


class CM7213:
    """Emulador de la videoterminal cubana CID-7205 (SUMCE SM-7213)."""

    def __init__(self, rom_path=ROM_PATH, chargen_path=CHARGEN_PATH,
                 variant="latin", caps_lock=False, status_bit3=1,
                 uart_8bit=True, host_echo=True):
        self.rom = open(rom_path, "rb").read()
        self.chargen = open(chargen_path, "rb").read()
        assert len(self.rom) == 2048 and len(self.chargen) == 2048

        self.m = Z80Machine()
        self.m.set_memory_block(0x0000, self.rom)
        for a in range(0x1000, 0x1800):
            self.m.memory[a] = 0

        # --- Estado de los straps de hardware --------------------------------
        # 0x6C: bit0 = UART 8 bits (1) / 7 bits (0)
        #       bit3 = UART bit7 (0 = forzar marca, 1 = dejarlo limpio)
        #       bit2 = Caps Lock (activo en bajo)
        #       bit1 = salida local lista (activo en bajo)
        #       bit5 = IRQ teclado, bit6 = IRQ UART, bit7 = IRQ video
        self.status_bit0 = 1 if uart_8bit else 0
        self.status_bit3 = 1 if status_bit3 else 0
        self.caps_lock = bool(caps_lock)
        self.local_ready = True

        # --- 8255 / KR580VV55A: estado, impresora, straps y parpadeo --------
        # El BIOS escribe 95h en 6Fh (modo) y luego comandos BSR en 6Fh.
        # 6Ch = PA (estado), 6Dh = PB (datos de impresora),
        # 6Eh = PC (handshake de impresora, strap de variante, salidas PC4-PC7).
        #
        # 95h = grupo A modo 0 (PA entrada, PC4-PC7 salida) y grupo B modo 1
        # (PB salida, PC0-PC2 handshake, PC3 entrada).  En modo 1:
        #   PC0 = /OBF (salida), PC1 = /ACK (entrada), PC2 = INTR (salida).
        # El firmware solo usa PC0 como "impresora lista" y PC3 como strap.
        self.cyrillic_strap = (variant == "cyrillic")
        self.ppi_control = 0x9B       # ultima palabra escrita en 6Fh
        self.ppi_mode_word = 0x00     # ultima palabra de modo (bit7=1)
        self.ppi_pc_out = 0x00        # latch de salida de PC
        self.ppi_pb_out = 0x00
        self.printer_ready = True     # el emulador simula una impresora siempre lista
        self.ppi_inte_b = False       # INTE B (PC2 en modo 1), por BSR 05h/03h
        self.ppi_log = []
        self.port75 = 0x00
        self.port3d = 0x00

        self.video_irq = False
        self.kbd_irq = False
        self.uart_rx = []            # bytes recibidos del host (cola viva)
        self.uart_rx_log = []        # historial de todo lo recibido (GUI)
        self.uart_tx = []            # bytes enviados al host
        self.printer = []
        self.local_out = []

        # Eco del host: simula una computadora que devuelve a la terminal
        # lo que esta le envia por la UART.  Es una comodidad del emulador,
        # no una funcion del BIOS.  Se activa por defecto para que al
        # teclear se vea el texto en pantalla.
        self.host_echo = bool(host_echo)
        self.echo_state = 0          # 0 normal, 1 tras ESC, 2 tras ESC /

        # Modo demostracion: permite mostrar los dos bancos de fuente a la
        # vez.  No es una pantalla real del hardware (el strap 6Eh bit 3
        # selecciona un solo banco); se usa solo para la vista de conjuntos.
        self.row_banks = None        # dict {fila: banco} o None

        # --- Modelo del CRTC 8275 --------------------------------------------
        self.crtc_cmd = None
        self.crtc_params = []
        self.crtc_cursor = [0, 0]    # columna, fila
        self.crtc_mode = {}          # parametros decodificados

        # --- Modelo del teclado 8279 -----------------------------------------
        self.kbd_key = None          # codigo 6 bits + D6 shift + D7 ctrl
        self.kbd_ready = False

        self.m.set_input_callback(self._inp)
        self.m.set_output_callback(self._out)
        self.m.set_breakpoint(MAIN)
        self.m.pc = 0x0000
        self.instructions = 0
        self.frames = 0

    # ------------------------------------------------------------- variante
    @property
    def cyrillic(self):
        return self.cyrillic_strap

    @property
    def port6e(self):
        """Lectura actual del puerto C del 8255 (para depuracion)."""
        return self._ppi_read_pc()

    @property
    def port6f(self):
        """Ultima palabra escrita en el control del 8255."""
        return self.ppi_control

    @property
    def font_bank(self):
        return 1 if self.cyrillic else 0

    @property
    def cell_height(self):
        return 12 if self.cyrillic else 10

    @property
    def frame_hz(self):
        return 50 if self.cyrillic else 60

    @property
    def screen_size(self):
        return (80 * 8, 24 * self.cell_height)

    def set_variant(self, variant):
        """Cambia el strap de variante (afecta fuente, teclado y altura)."""
        self.cyrillic_strap = (variant == "cyrillic")

    # ------------------------------------------------------------- 8255 PPI
    def _ppi_write_control(self, v):
        """Decodifica la palabra de modo y los comandos BSR del 8255.

        Formato BSR estandar del 8255: D7=0, D6-D4=0, D3-D1 = numero de
        pin (0-7), D0 = 1 para poner y 0 para limpiar.  Por eso:
          03h -> set PC1      0Dh -> set PC6      05h -> set PC2
          09h -> set PC4      08h -> reset PC4    0Fh -> set PC7
        En modo 1, un BSR sobre PC2 actua sobre el flip-flop INTE B, no
        sobre el pin INTR.  El BIOS lo usa en PRN_READY cuando la
        impresora no responde; el emulador lo registra como ppi_inte_b.
        """
        self.ppi_control = v
        if v & 0x80:
            # Palabra de modo: 95h = grupo A modo 0 (PA entrada, PC4-7
            # salida), grupo B modo 1 (PB salida, PC0-2 handshake, PC3
            # entrada por D0=1).
            self.ppi_mode_word = v
            self.ppi_group_a_mode = (v >> 5) & 0x03
            self.ppi_pa_input = bool(v & 0x10)
            self.ppi_pc_upper_output = not bool(v & 0x08)
            self.ppi_group_b_mode = (v >> 2) & 0x01
            self.ppi_pb_output = not bool(v & 0x02)
            self.ppi_log.append(("MODO", v))
            if len(self.ppi_log) > 256:
                del self.ppi_log[:128]
        else:
            # Comando BSR: D3-D1 = pin, D0 = set/reset.
            bit = (v >> 1) & 0x07
            setbit = bool(v & 0x01)
            if setbit:
                self.ppi_pc_out |= (1 << bit)
            else:
                self.ppi_pc_out &= ~(1 << bit)
            if bit == 2:
                # En modo 1, PC2 es INTE B (habilitacion de INTR B).
                self.ppi_inte_b = setbit
            self.ppi_log.append(("BSR", bit, setbit))
            if len(self.ppi_log) > 256:
                del self.ppi_log[:128]

    def _ppi_write_pc(self, v):
        """Escribe el latch de PC; PC7-4 y PC2 son salidas en este modo."""
        self.ppi_pc_out = (self.ppi_pc_out & ~0xF4) | (v & 0xF4)

    def _ppi_write_pb(self, v):
        """Escribe PB; el 0 de PRN_READY es una sonda, no un dato impreso."""
        self.ppi_pb_out = v
        if v:
            self.printer.append(v)

    def _ppi_read_pc(self):
        """Lee PC con el modelo simple del emulador.

        - PC7-PC4: latch de salida (PC7 se alterna para el parpadeo).
        - PC3: strap de variante (entrada).
        - PC2: 0; el emulador no genera interrupciones de impresora.
        - PC1: 1 (/ACK inactivo).
        - PC0: 1 (/OBF inactivo) porque la impresora simulada siempre
          acepta el dato.  El BIOS solo comprueba este bit.
        """
        v = self.ppi_pc_out & 0xF0          # PC7-PC4: latch de salida
        if self.cyrillic_strap:
            v |= 0x08                       # PC3: strap de variante
        v |= 0x02                           # PC1: /ACK inactivo
        if self.printer_ready:
            v |= 0x01                       # PC0: /OBF inactivo = lista
        return v

    # ------------------------------------------------------------------ E/S
    def _status(self):
        v = self.status_bit0 | (self.status_bit3 << 3)
        if self.local_ready:
            v &= ~0x02
        else:
            v |= 0x02
        if not self.caps_lock:       # Caps Lock activo en bajo
            v |= 0x04
        if self.kbd_irq or self.kbd_ready:
            v |= 0x20
        if self.uart_rx:
            v |= 0x40
        if self.video_irq:
            v |= 0x80
        return v

    def _inp(self, port):
        p = port & 0xFF
        if p == CRTC_CMD:
            return self.port3d
        if p == UART_DATA:
            if self.uart_rx:
                return self.uart_rx.pop(0) & 0xFF
            return 0x00
        if p == UART_CTRL:
            # 8251: bit0 TxRDY, bit1 RxRDY, bits 4-5 overrun/framing.
            v = 0x01
            if self.uart_rx:
                v |= 0x02
            return v
        if p == STATUS:
            v = self._status()
            # El handler de video no relee el CRTC: la lectura de STATUS
            # se usa como reconocimiento de la interrupcion de video.
            if self.video_irq:
                self.video_irq = False
            return v
        if p == IO_LATCH:
            return self._ppi_read_pc()
        if p == PRN_DATA:
            return self.ppi_pb_out
        if p == VID_CTRL:
            return self.ppi_control
        if p == KBD_DATA:
            self.kbd_ready = False
            self.kbd_irq = False
            return self.kbd_key if self.kbd_key is not None else 0x00
        if p == KBD_CTRL:
            # 8279: los 3 bits bajos indican cuantas teclas hay en la FIFO.
            return 0x01 if self.kbd_ready else 0x00
        return 0xFF

    def _out(self, port, value):
        p = port & 0xFF
        v = value & 0xFF
        if p == CRTC_DATA:
            self.crtc_params.append(v)
            if self.crtc_cmd == 0x00 and len(self.crtc_params) >= 4:
                self._decode_crtc(self.crtc_params[:4])
            if self.crtc_cmd == 0x80 and len(self.crtc_params) >= 2:
                self.crtc_cursor = [self.crtc_params[-2], self.crtc_params[-1]]
        elif p == CRTC_CMD:
            self.crtc_cmd = v
            if v != 0x80:
                self.crtc_params = []
        elif p == UART_DATA:
            self.uart_tx.append(v)
            if self.host_echo:
                self._host_echo(v)
        elif p == UART_CTRL:
            pass
        elif p == PRN_DATA:
            self._ppi_write_pb(v)
        elif p == IO_LATCH:
            self._ppi_write_pc(v)
        elif p == VID_CTRL:
            self._ppi_write_control(v)
        elif p == KBD_CTRL:
            self.port75 = v
            if v == 0xC2:
                self.kbd_ready = False
                self.kbd_irq = False
        elif p == LOCAL_OUT:
            self.local_out.append(v)

    def _rx_queue(self, data):
        """Encola bytes para la terminal y los registra para la GUI."""
        self.uart_rx.extend(data)
        self.uart_rx_log.extend(data)

    def _host_echo(self, v):
        """Eco del host: reenvia a la terminal lo que esta transmite.

        Simula una computadora que hace eco de lo que recibe.  No es una
        funcion del BIOS: el BIOS solo escribe el caracter en la UART.
        Se filtran las secuencias ESC (flechas, PF1-PF3, IDENT) para no
        realimentar comandos, y se traducen CR/BS a secuencias de pantalla.
        """
        if not self.host_echo:
            return
        if self.echo_state == 1:
            # Segundo byte de una secuencia ESC.  Las flechas (ESC A/B/C/D)
            # se devuelven para que el cursor se mueva; los comandos
            # ESC P/Q/R y la respuesta IDENT (ESC / K o ESC / L) no se
            # devuelven para no realimentar comandos.
            if v in (0x41, 0x42, 0x43, 0x44):
                self._rx_queue((0x1B, v))
                self.echo_state = 0
            elif v == 0x2F:
                self.echo_state = 2
            else:
                self.echo_state = 0
            return
        if self.echo_state == 2:
            self.echo_state = 0
            return
        if v == 0x1B:
            self.echo_state = 1
            return
        if v == 0x0D:                 # CR -> CR LF, como un host
            self._rx_queue((0x0D, 0x0A))
        elif v == 0x08:               # BS -> BS espacio BS (borrado)
            self._rx_queue((0x08, 0x20, 0x08))
        elif v in (0x09, 0x0A):       # TAB, LF
            self._rx_queue((v,))
        elif 0x20 <= v <= 0x7E:       # imprimibles
            self._rx_queue((v,))
        # Otros controles no se ecoan.

    def set_host_echo(self, enabled):
        """Activa o desactiva el eco del host."""
        self.host_echo = bool(enabled)
        if not self.host_echo:
            self.echo_state = 0

    def _decode_crtc(self, p):
        """Decodifica los 4 parametros del 8275 (Reset -> Parametros)."""
        if len(p) < 4:
            return
        b1, b2, b3, b4 = p
        self.crtc_mode = {
            "spaced_rows": bool(b1 & 0x80),
            "chars_per_row": (b1 & 0x7F) + 1,
            "vrtc_rows": ((b2 >> 6) & 0x03) + 1,
            "rows_per_frame": (b2 & 0x3F) + 1,
            "underline": (b3 >> 4) & 0x0F,
            "lines_per_row": (b3 & 0x0F) + 1,
            "line_mode": (b4 >> 7) & 1,
            "field_attr": (b4 >> 6) & 1,
            "cursor": (b4 >> 4) & 0x03,
            "hrtc": (b4 & 0x0F) + 2,
        }

    # ------------------------------------------------------------ ejecucion
    def run_to_main(self, max_loops=200000):
        """Ejecuta hasta volver al bucle principal (breakpoint en 0x00D3).

        El paquete z80 detiene la ejecucion *antes* de la instruccion del
        breakpoint; si ya estamos en 0x00D3 hay que ejecutar esa instruccion
        para no quedarnos bloqueados.
        """
        if self.m.pc == MAIN:
            self.m.step_over_breakpoint()
        for _ in range(max_loops):
            self.m.run()
            self.instructions += 1
            if self.m.pc == MAIN:
                return True
        return False

    def irq(self):
        """Intenta una interrupcion enmascarada si el BIOS las habilita."""
        if self.m.iff1:
            self.m.on_handle_active_int()

    def boot(self, clear_screen=True):
        """Arranca el BIOS y deja la CPU lista para ejecucion por rodajas."""
        ok = self.run_to_main()
        self.m.clear_breakpoint(MAIN)
        if clear_screen:
            # El BIOS deja la VRAM a 0xFF y marca las 24 filas como sucias.
            # En hardware real se limpian una por frame; aqui lo hacemos en
            # ráfaga para que la ventana aparezca limpia de inmediato.
            for _ in range(24):
                self.video_irq = True
                self.irq()
                self.run_to_main()
            # El contador de filas del BIOS no se reinicia solo; lo
            # reiniciamos para evitar el desbordamiento latente del indice.
            self.m.memory[VID_ROW_IDX] = 0
        return ok

    def run_ticks(self, ticks):
        """Ejecuta aproximadamente `ticks` ciclos de CPU."""
        self.m.ticks_to_stop = int(ticks)
        self.m.run()

    def pump(self, ticks=50000):
        """Ejecuta una rodaja atendiendo interrupciones pendientes."""
        remaining = int(ticks)
        for _ in range(32):
            pending = (self.video_irq or self.uart_rx or
                       self.kbd_irq or self.kbd_ready)
            if self.m.iff1 and pending:
                self.irq()
                slice_ticks = min(2000, remaining)
                self.run_ticks(slice_ticks)
                remaining -= slice_ticks
                if remaining <= 0:
                    return
            else:
                break
        if remaining > 0:
            self.run_ticks(remaining)

    def send_async(self, data):
        """Encola datos del host sin bloquear (para la GUI)."""
        if isinstance(data, str):
            data = data.encode("latin-1", errors="replace")
        self._rx_queue(data)

    def key_async(self, code, shift=False, ctrl=False):
        """Pulsa una tecla sin bloquear; el pump hara el resto."""
        self.kbd_key = ((code & 0x3F) | (0x40 if shift else 0) |
                        (0x80 if ctrl else 0))
        self.kbd_ready = True
        self.kbd_irq = True

    def service_uart(self, max_chars=200):
        """Introduce en la UART los bytes pendientes, uno por interrupcion."""
        n = 0
        while self.uart_rx and n < max_chars:
            self.irq()
            self.run_to_main()
            n += 1
        return n

    def process_pending(self, max_loops=50000):
        """Deja que el bucle principal consuma el buffer de teclado."""
        for _ in range(max_loops):
            if self.m.memory[KB_COUNT] == 0:
                return True
            self.run_to_main()
        return False

    def send(self, data):
        if isinstance(data, str):
            data = data.encode("latin-1", errors="replace")
        self._rx_queue(data)
        self.service_uart()
        self.process_pending()

    def has_dirty_rows(self):
        """True si alguna fila tiene el bit 7 (pendiente de borrar)."""
        return any(self.m.memory[ROW_PTR + r] & 0x80 for r in range(24))

    # --------------------------------------------------- demostracion de fuentes
    def clear_showcase(self):
        """Vuelve al modo normal de un solo banco."""
        self.row_banks = None

    def _write_row(self, row, col, data):
        """Escribe bytes directamente en la VRAM de una fila (solo demo)."""
        base = self.row_address(row)
        for i, value in enumerate(data):
            if 0 <= col + i < 80:
                self.m.memory[base + col + i] = value & 0xFF

    def fill_charset_demo(self):
        """Llena la pantalla con los dos bancos de 128 glifos para comparar.

        Es una vista de documentacion: el hardware real solo puede mostrar
        un banco a la vez, porque el strap 6Eh bit 3 es global.  La fila 0
        y la fila 4 llevan el rotulo; las filas 1-2 usan el banco latino y
        las filas 5-6 el cirilico.  Los codigos 00h-1Fh son los
        seudograficos compartidos; 20h-7Fh cambian de banco.
        """
        # Limpiar toda la VRAM visible con espacios y quitar el bit sucio.
        for r in range(24):
            base = self.row_address(r)
            for c in range(80):
                self.m.memory[base + c] = 0x20
            self.m.memory[ROW_PTR + r] &= 0x7F

        # Rotulos y rangos de codigos.
        self._write_row(0, 8, b"BANCO 0 - LATINO / ASCII   CODIGOS 00-3F / 40-7F")
        self._write_row(1, 8, bytes(range(0x00, 0x40)))
        self._write_row(2, 8, bytes(range(0x40, 0x80)))
        self._write_row(3, 8, b"-" * 64)
        self._write_row(4, 8, b"BANCO 1 - CIRILICO KOI-7 N2   CODIGOS 00-3F / 40-7F")
        self._write_row(5, 8, bytes(range(0x00, 0x40)))
        self._write_row(6, 8, bytes(range(0x40, 0x80)))
        self._write_row(7, 8, b"-" * 64)

        # Notas al pie.
        self._write_row(9, 8, b"00-1F: SEUDOGRAFICOS COMPARTIDOS")
        self._write_row(10, 8, b"20-7F: LATIN/ASCII (BANCO 0) O KOI-7 N2 (BANCO 1)")
        self._write_row(11, 8, b"EL BANCO REAL SE SELECCIONA CON EL STRAP 6Eh BIT 3")
        self._write_row(12, 8, b"VISTA DE DEMOSTRACION: EL HARDWARE MUESTRA UN SOLO BANCO")

        # Los rotulos y las notas se dibujan siempre con el banco latino;
        # solo las dos filas de glifos cirilicos usan el banco 1.
        self.row_banks = {r: 0 for r in range(24)}
        for r in range(5, 7):
            self.row_banks[r] = 1

        # El cursor de bloque no debe tapar un glifo de la tabla.
        self.crtc_cursor = [0, 23]

    def request_video(self):
        """Pide una IRQ de video, evitando el desbordamiento del indice.

        El BIOS incrementa VID_ROW_IDX en cada IRQ de video y solo lo
        reinicia en el IRQ_END de teclado/UART.  Si se deja correr sin
        teclado ni datos serie, el indice llega a 24 y lee variables como
        punteros de fila.  El hardware real probablemente recibe alguna
        interrupcion adicional; el emulador lo corrige aqui.
        """
        if self.m.memory[VID_ROW_IDX] >= 24:
            self.m.memory[VID_ROW_IDX] = 0
        self.video_irq = True

    def video_tick(self):
        """Simula una interrupcion de video (barrido de una fila sucia)."""
        self.request_video()
        self.frames += 1
        self.irq()
        self.run_to_main()

    def key(self, code, shift=False, ctrl=False):
        """Pulsa una tecla: code 0-63, D6=shift, D7=ctrl."""
        self.kbd_key = ((code & 0x3F) | (0x40 if shift else 0) |
                        (0x80 if ctrl else 0))
        self.kbd_ready = True
        self.kbd_irq = True
        self.irq()
        self.run_to_main()
        # Si era una tecla especial (4,5,6,0x3C-0x3F), el BIOS deja
        # KEY_LATCH != 0 y envia el segundo byte en la siguiente IRQ.
        if self.m.memory[KEY_LATCH] != 0:
            self.kbd_irq = True
            self.irq()
            self.run_to_main()

    # -------------------------------------------------------------- pantalla
    def row_address(self, row):
        p = self.m.memory[ROW_PTR + row]
        return 0x1000 + ((p & 0x7F) << 4)

    def screen_text(self):
        lines = []
        for r in range(24):
            base = self.row_address(r)
            chars = []
            for c in range(80):
                ch = self.m.memory[base + c] & 0x7F
                if 0x20 <= ch < 0x7F:
                    chars.append(chr(ch))
                else:
                    chars.append(" ")
            lines.append("".join(chars).rstrip())
        return "\n".join(lines)

    def screen_image(self, scale=2, fg=None, bg=None, cursor_on=True,
                     scanlines=False, phosphor="green", interlaced=True):
        """Devuelve una PIL.Image de la pantalla, con celdas 8x10/8x12.

        Si `interlaced` es True, cada linea activa se duplica verticalmente
        para representar el barrido entrelazado del CRT: los dos campos
        muestran la misma informacion, de modo que el contenido se ve
        duplicado en vertical (640x480 a 60 Hz, 640x576 a 50 Hz).
        """
        if fg is None or bg is None:
            pfg, pbg = PHOSPHORS.get(phosphor, PHOSPHORS["green"])
            fg = pfg if fg is None else fg
            bg = pbg if bg is None else bg
        cw, ch = 8, self.cell_height
        W, H = 80 * cw, 24 * ch
        img = Image.new("RGB", (W, H), bg)
        px = img.load()
        default_bank = self.font_bank
        cr, cc = self.crtc_cursor[1], self.crtc_cursor[0]
        showcase = self.row_banks is not None

        for r in range(24):
            base = self.row_address(r)
            bank = self.row_banks.get(r, default_bank) if showcase else default_bank
            for c in range(80):
                code = self.m.memory[base + c] & 0x7F
                glyph = self.chargen[bank * 1024 + code * 8:
                                     bank * 1024 + code * 8 + 8]
                x0, y0 = c * cw, r * ch
                is_cursor = (cursor_on and not showcase and
                             r == cr and c == cc and
                             0 <= cr < 24 and 0 <= cc < 80)
                if is_cursor:
                    # Cursor de bloque a video inverso del 8275 (CC=00).
                    for y in range(ch):
                        for x in range(cw):
                            px[x0 + x, y0 + y] = fg
                    ink, paper = bg, fg
                else:
                    ink, paper = fg, bg
                for y in range(8):
                    b = glyph[y]
                    if not b:
                        continue
                    for x in range(8):
                        if b & (0x80 >> x):
                            px[x0 + x, y0 + y] = ink
        if interlaced:
            # Entrelazado: los dos campos repiten las mismas lineas.
            # La duplicacion vertical conserva el aspecto 4:3 del CRT.
            img = img.resize((W, H * 2), Image.NEAREST)
            H *= 2
            px = img.load()
        if scanlines:
            for y in range(1, H, 2):
                for x in range(W):
                    rr, gg, bb = px[x, y]
                    px[x, y] = (rr * 3 // 4, gg * 3 // 4, bb * 3 // 4)
        if scale != 1:
            img = img.resize((W * scale, H * scale), Image.NEAREST)
        return img

    def render(self, path="pantalla_CM7213.png", scale=3, bank=None,
               phosphor="green", cursor_on=True, interlaced=True):
        if bank is not None:
            # Compatibilidad: permite forzar el banco de fuente.
            old = self.cyrillic_strap
            self.cyrillic_strap = bool(bank)
            try:
                img = self.screen_image(scale=scale, phosphor=phosphor,
                                        cursor_on=cursor_on,
                                        interlaced=interlaced)
            finally:
                self.cyrillic_strap = old
        else:
            img = self.screen_image(scale=scale, phosphor=phosphor,
                                    cursor_on=cursor_on,
                                    interlaced=interlaced)
        img.save(path)
        return path

    # ------------------------------------------------------------- depuracion
    def status_line(self):
        m = self.m
        return ("PC=%04X SP=%04X  cursor=%02d,%02d  idx=%02X  "
                "6E=%02X PPI=%02X/%02X  %s%s%s%s%s" % (
                    m.pc, m.sp, self.crtc_cursor[1], self.crtc_cursor[0],
                    m.memory[VID_ROW_IDX], self.port6e,
                    self.ppi_mode_word, self.ppi_control,
                    "GRAF " if m.memory[GRAPH_MODE] else "",
                    "PAG " if m.memory[PAGE_MODE] else "",
                    "LOCAL " if m.memory[LOCAL_MODE] else "",
                    "AUX " if m.memory[AUX_MODE] else "",
                    "INTEB" if self.ppi_inte_b else ""))


# ---------------------------------------------------------------------------
# Demo headless
# ---------------------------------------------------------------------------
def demo(png_path=None):
    vm = CM7213()
    print("Arrancando BIOS...")
    ok = vm.boot()
    print("  bucle principal:", ok, "PC=%04X SP=%04X" % (vm.m.pc, vm.m.sp))
    print("  CRTC:", vm.crtc_mode)
    print("  cursor CRTC:", vm.crtc_cursor, "puerto 6F=%02X" % vm.port6f)
    print("  pantalla inicial:\n" + vm.screen_text())

    vm.send("HELLO, WORLD!\r\n")
    print("\nTras HELLO:\n" + vm.screen_text())

    # ESC Y fila columna (la secuencia efectiva; ESC O queda muerta por el
    # bug del parser en 0x01CA).  Los parametros van sumados a 0x20.
    vm.send("\x1bY\x20\x25")
    vm.send("X")
    print("\nTras ESC Y 0,5 + X:\n" + vm.screen_text())

    vm.send("\x1bE")           # clear screen
    print("\nTras ESC E:\n" + vm.screen_text())

    # Modo grafico: ESC F y caracteres 0x5F..0x7E -> glifos 0x00..0x1F
    vm.send("\x1bF")
    vm.send(bytes(range(0x5F, 0x7F)))
    print("\nTras ESC F + graficos:\n" + vm.screen_text())

    vm.send("\x1bG")           # fin de modo grafico
    vm.send("\x1bH")           # home
    vm.send("FIN\r\n")

    if png_path:
        print("\nPNG:", vm.render(png_path))
    return vm


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", default="pantalla_CM7213.png")
    ap.add_argument("--variant", choices=("latin", "cyrillic"),
                    default="latin")
    args = ap.parse_args()
    demo(args.png)
