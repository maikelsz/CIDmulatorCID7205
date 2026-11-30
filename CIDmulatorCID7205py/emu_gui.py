#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
emu_gui.py - Emulador con ventana de la videoterminal cubana CID-7205
(designacion SUMCE SM-7213).

Abre una ventana Tkinter que muestra la pantalla real del terminal (80x24
celdas de 8x10 u 8x12), permite teclear con el teclado del PC, enviar texto
y secuencias ESC por la UART, y registra el trafico de la UART y la impresora.

Uso:
    python emu_gui.py
    python emu_gui.py --variant cyrillic --phosphor amber
    python emu_gui.py --screenshot captura.png   # demo automatica y captura

Requiere: pip install z80 pillow
"""
import os
import sys
import time
import argparse
import tkinter as tk
from tkinter import ttk, scrolledtext

from PIL import Image, ImageTk, ImageGrab

from emu_cm7213 import CM7213, PHOSPHORS
from comunicaciones import (
    DEFAULT_BAUD, DEFAULT_HOST, DEFAULT_PATH, DEFAULT_PORT, CommError,
    SerialLink, TransportManager, parse_ws_uri,
)

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Teclado fisico: la tabla del BIOS esta ordenada por matriz, no por QWERTY.
# Cada entrada es (codigo 0-63, shift).  El BIOS traduce el codigo segun la
# variante (latina o cirilica) y aplica Shift/Caps Lock/Ctrl.
# ---------------------------------------------------------------------------
KEYMAP = {
    # fila de numeros
    "1": (2, False), "2": (12, False), "3": (16, False), "4": (20, False),
    "5": (24, False), "6": (28, False), "7": (32, False), "8": (36, False),
    "9": (40, False), "0": (44, False),
    # letras (posicion fisica en la matriz)
    "q": (9, False), "w": (13, False), "e": (17, False), "r": (21, False),
    "t": (25, False), "y": (29, False), "u": (33, False), "i": (37, False),
    "o": (41, False), "p": (45, False),
    "a": (10, False), "s": (14, False), "d": (18, False), "f": (22, False),
    "g": (26, False), "h": (30, False), "j": (34, False), "k": (38, False),
    "l": (42, False),
    "z": (11, False), "x": (15, False), "c": (19, False), "v": (23, False),
    "b": (27, False), "n": (31, False), "m": (35, False),
    # signos que el teclado del terminal tiene como teclas propias
    ",": (39, False), ".": (43, False), ";": (46, False), "/": (47, False),
    "-": (48, False), "`": (49, False), ":": (50, False), "|": (51, False),
    "~": (52, False), "{": (53, False), "}": (54, False), "_": (55, False),
    " ": (7, False),
}

# Caracteres que en el terminal se obtienen con Shift + otra tecla.
SHIFTED = {
    "!": "1", '"': "2", "#": "3", "$": "4", "%": "5", "&": "6",
    "'": "7", "(": "8", ")": "9", "=": "-", "<": ",", ">": ".",
    "?": "/", "@": "`", "[": "{", "]": "}", "\\": "|", "^": "~",
    "*": ":",
}

SPECIAL = {
    "Escape": (0, False), "Tab": (1, False), "BackSpace": (56, False),
    "Return": (58, False), "Delete": (59, False),
    "Up": (60, False), "Down": (61, False), "Left": (62, False),
    "Right": (63, False), "Prior": (3, False), "Next": (3, False),
    "F1": (4, False), "F2": (5, False), "F3": (6, False),
    "Print": (8, False), "Insert": (8, False),
}

# Secuencias ESC efectivas (el parser del BIOS tiene un corrimiento a partir
# de la letra M; se usan las letras que realmente llegan a cada rutina).
ESC_BUTTONS = [
    ("Limpiar",        b"\x1bE"),
    ("Home",           b"\x1bH"),
    ("Graficos",       b"\x1bF"),
    ("Texto",          b"\x1bG"),
    ("Identificar",    b"\x1bZ"),
    ("Pagina ON",      b"\x1b["),
    ("Pagina OFF",     b"\x1b\\"),
    ("Impr. pantalla", b"\x1b]"),
    ("Impr. linea",    b"\x1bV"),
    ("Auto ON",        b"\x1b^"),
    ("Auto OFF",       b"\x1b_"),
    ("Borrar linea",   b"\x1bJ"),
    ("Borrar resto",   b"\x1bK"),
    ("Indice inverso", b"\x1bI"),
    ("Reset suave",    b"\x1bb"),
    ("Parpadeo ON",    b"\x1bc"),
    ("Parpadeo OFF",   b"\x1bd"),
    ("Campana",        b"\x07"),
]

PHOSPHOR_NAMES = [
    ("Verde P1", "green"),
    ("Ambar", "amber"),
    ("Blanco", "white"),
    ("Azul", "blue"),
    ("Cian", "cyan"),
]


class TerminalGUI:
    def __init__(self, root, variant="latin", phosphor="green", scale=1,
                 screenshot=None, comm_config=None):
        self.root = root
        self.variant = variant
        self.phosphor = phosphor
        self.scale = scale
        self.screenshot_path = screenshot
        self.comm_config = dict(comm_config or {})

        self.root.title("CID-7205 - Emulador de videoterminal (SUMMCE SM-7213)")
        self.root.configure(bg="#101418")
        self.root.geometry("1280x720")
        self.root.minsize(1000, 620)

        self.vm = CM7213(variant=variant)
        self.vm.boot()
        self.vm.set_variant(variant)

        self.host_queue = bytearray()
        self.flow_stopped = False
        self.flow_stop_time = 0.0
        self.tx_seen = 0
        self.rx_seen = 0
        self.prn_seen = 0
        self.cursor_phase = True
        self.last_blink = time.perf_counter()
        self.last_time = time.perf_counter()
        self.frame_accum = 0.0
        self.cycles_per_frame = 20000
        self.running = True
        self.last_screen_key = None
        self.photo = None
        self.shift_down = False
        self.ctrl_down = False
        self.charset_mode = False

        # Comunicaciones externas: un solo transporte activo.
        self.comm = TransportManager()
        self.comm_tx_seen = 0
        self.comm_echo_before = True
        self.comm_last_state = ""

        self._build_ui()
        self._bind_keys()
        self._apply_comm_config()
        self._update_screen(force=True)
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(8, self._tick)

        if screenshot:
            # Demo automatica para verificar que la ventana se abre y capturar.
            self.root.after(400, lambda: self._demo_and_capture())

    # ------------------------------------------------------------------ UI
    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#101418")
        style.configure("TLabel", background="#101418", foreground="#d8e0e8")
        style.configure("Title.TLabel", font=("Consolas", 14, "bold"),
                        foreground="#6ff0a0")
        style.configure("Small.TLabel", font=("Consolas", 9),
                        foreground="#8fa0b0")
        style.configure("TButton", font=("Consolas", 9))
        style.configure("TCheckbutton", background="#101418",
                        foreground="#d8e0e8")
        style.configure("TNotebook", background="#101418", borderwidth=0)
        style.configure("TNotebook.Tab", font=("Consolas", 9))
        style.configure("TLabelframe", background="#101418",
                        foreground="#d8e0e8")
        style.configure("TLabelframe.Label", background="#101418",
                        foreground="#8fa0b0", font=("Consolas", 9, "bold"))
        style.configure("TRadiobutton", background="#101418",
                        foreground="#d8e0e8")

        top = ttk.Frame(self.root, padding=(8, 6))
        top.pack(side=tk.TOP, fill=tk.X)
        ttk.Label(top, text="CID-7205", style="Title.TLabel").pack(side=tk.LEFT)
        ttk.Label(top, text="  videoterminal cubana (SUMMCE SM-7213) - "
                           "Z80 / 8275 / 8279 / 8251",
                  style="Small.TLabel").pack(side=tk.LEFT, padx=(4, 12))

        ttk.Label(top, text="Variante:").pack(side=tk.LEFT)
        self.variant_var = tk.StringVar(
            value="Cirilica 50 Hz" if self.variant == "cyrillic" else "Latina 60 Hz")
        cb = ttk.Combobox(top, textvariable=self.variant_var, width=15,
                          state="readonly", values=["Latina 60 Hz",
                                                    "Cirilica 50 Hz"])
        cb.pack(side=tk.LEFT, padx=(4, 10))
        cb.bind("<<ComboboxSelected>>", lambda e: self._change_variant())

        ttk.Label(top, text="Fosforo:").pack(side=tk.LEFT)
        self.phos_var = tk.StringVar(
            value=next(n for n, k in PHOSPHOR_NAMES if k == self.phosphor))
        cb2 = ttk.Combobox(top, textvariable=self.phos_var, width=9,
                           state="readonly",
                           values=[n for n, _ in PHOSPHOR_NAMES])
        cb2.pack(side=tk.LEFT, padx=(4, 10))
        cb2.bind("<<ComboboxSelected>>", lambda e: self._change_phosphor())

        ttk.Label(top, text="Zoom:").pack(side=tk.LEFT)
        self.scale_var = tk.StringVar(value=str(self.scale))
        cb3 = ttk.Combobox(top, textvariable=self.scale_var, width=3,
                           state="readonly", values=["1", "2", "3"])
        cb3.pack(side=tk.LEFT, padx=(4, 10))
        cb3.bind("<<ComboboxSelected>>", lambda e: self._change_scale())

        # Segunda fila de la barra: modos y acciones.
        top2 = ttk.Frame(self.root, padding=(8, 0, 8, 6))
        top2.pack(side=tk.TOP, fill=tk.X)
        self.caps_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(top2, text="Bloq Mayus", variable=self.caps_var,
                        command=self._toggle_caps).pack(side=tk.LEFT, padx=(0, 8))
        self.scan_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(top2, text="Lineas CRT", variable=self.scan_var,
                        command=lambda: self._update_screen(force=True)).pack(
                            side=tk.LEFT, padx=(0, 8))
        # Eco del host: simula la computadora que devuelve a la terminal lo
        # que esta le envia.  Es una comodidad del emulador, no una funcion
        # del BIOS.  Arranca activado para que al teclear se vea el texto.
        self.echo_var = tk.BooleanVar(value=True)
        self.echo_check = ttk.Checkbutton(
            top2, text="Eco local (host)", variable=self.echo_var,
            command=self._toggle_echo)
        self.echo_check.pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(top2, text="Reiniciar", command=self._reset).pack(
            side=tk.LEFT, padx=(0, 4))
        ttk.Button(top2, text="Conjuntos", command=self._show_charsets).pack(
            side=tk.LEFT, padx=(0, 4))
        ttk.Button(top2, text="Terminal", command=self._show_terminal).pack(
            side=tk.LEFT, padx=(0, 4))

        # --- zona central: pantalla + panel de control ---------------------
        center = ttk.Frame(self.root, padding=(8, 0))
        center.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        screen_frame = tk.Frame(center, bg="#20262c", bd=2, relief=tk.SUNKEN)
        screen_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        # Canvas negro que ocupa toda la seccion izquierda.  La imagen se
        # estira al tamano disponible; el entrelazado se simula duplicando
        # las lineas en screen_image().
        self.screen_canvas = tk.Canvas(screen_frame, bg="black", bd=0,
                                       highlightthickness=0, takefocus=True)
        self.screen_canvas.pack(fill=tk.BOTH, expand=True, padx=3, pady=3)
        self.screen_canvas.bind(
            "<Button-1>", lambda e: self.screen_canvas.focus_set())
        self.screen_canvas.bind(
            "<Configure>", lambda e: self._update_screen(force=True))

        side = ttk.Frame(center, padding=(10, 0, 0, 0), width=430)
        side.pack(side=tk.LEFT, fill=tk.BOTH, expand=False)
        side.pack_propagate(False)

        self.notebook = ttk.Notebook(side)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self._build_input_tab()
        self._build_key_tab()
        self._build_log_tab()
        self._build_comm_tab()

        # --- barra de estado ------------------------------------------------
        status = ttk.Frame(self.root, padding=(8, 4))
        status.pack(side=tk.BOTTOM, fill=tk.X)
        self.status_var = tk.StringVar(value="Arrancando...")
        ttk.Label(status, textvariable=self.status_var,
                  style="Small.TLabel").pack(side=tk.LEFT)
        self.flow_var = tk.StringVar(value="")
        ttk.Label(status, textvariable=self.flow_var,
                  style="Small.TLabel").pack(side=tk.RIGHT)

    def _build_input_tab(self):
        tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(tab, text="Entrada")

        ttk.Label(tab, text="Texto para la UART (host -> terminal):").pack(
            anchor=tk.W)
        row = ttk.Frame(tab)
        row.pack(fill=tk.X, pady=(2, 4))
        self.input_entry = ttk.Entry(row, font=("Consolas", 10))
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind("<Return>", lambda e: self._send_entry())
        ttk.Button(row, text="Enviar", command=self._send_entry).pack(
            side=tk.LEFT, padx=(4, 0))

        ttk.Label(tab, text="Secuencias ESC efectivas:", style="Small.TLabel").pack(
            anchor=tk.W, pady=(6, 2))
        grid = ttk.Frame(tab)
        grid.pack(fill=tk.X)
        for i, (name, seq) in enumerate(ESC_BUTTONS):
            b = ttk.Button(grid, text=name,
                           command=lambda s=seq: self._send_host(s))
            b.grid(row=i // 3, column=i % 3, sticky="ew", padx=1, pady=1)
        for c in range(3):
            grid.columnconfigure(c, weight=1)

        row2 = ttk.Frame(tab)
        row2.pack(fill=tk.X, pady=(8, 2))
        ttk.Label(row2, text="Cursor (ESC Y): fila").pack(side=tk.LEFT)
        self.row_spin = tk.Spinbox(row2, from_=0, to=23, width=4,
                                   font=("Consolas", 9))
        self.row_spin.pack(side=tk.LEFT, padx=(2, 8))
        ttk.Label(row2, text="columna").pack(side=tk.LEFT)
        self.col_spin = tk.Spinbox(row2, from_=0, to=79, width=4,
                                   font=("Consolas", 9))
        self.col_spin.pack(side=tk.LEFT, padx=(2, 8))
        ttk.Button(row2, text="Mover cursor",
                   command=self._send_cursor).pack(side=tk.LEFT)

        ttk.Label(tab, text="Nota: los parametros de ESC Y se envian sumados a "
                           "0x20, como espera el BIOS.\n"
                           "El texto se envia byte a byte respetando XON/XOFF.",
                  style="Small.TLabel", wraplength=390,
                  justify=tk.LEFT).pack(anchor=tk.W, pady=(8, 0))

    def _build_key_tab(self):
        tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(tab, text="Teclado")

        ttk.Label(tab, text="Teclas especiales (equivalentes al teclado real):",
                  style="Small.TLabel").pack(anchor=tk.W)
        keys = [
            ("ESC", 0), ("TAB", 1), ("BS", 56), ("DEL", 59), ("CR", 58),
            ("LF", 57), ("SPACE", 7), ("PAGE", 3), ("PRINT", 8),
            ("PF1", 4), ("PF2", 5), ("PF3", 6),
            ("UP", 60), ("DOWN", 61), ("LEFT", 62), ("RIGHT", 63),
        ]
        grid = ttk.Frame(tab)
        grid.pack(fill=tk.X, pady=(2, 6))
        for i, (name, code) in enumerate(keys):
            b = ttk.Button(grid, text=name, width=7,
                           command=lambda c=code: self._press(c))
            b.grid(row=i // 4, column=i % 4, sticky="ew", padx=1, pady=1)
        for c in range(4):
            grid.columnconfigure(c, weight=1)

        ttk.Label(tab, text="Modificadores:", style="Small.TLabel").pack(
            anchor=tk.W, pady=(6, 2))
        mods = ttk.Frame(tab)
        mods.pack(fill=tk.X)
        self.shift_var = tk.BooleanVar(value=False)
        self.ctrl_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(mods, text="Shift", variable=self.shift_var).pack(
            side=tk.LEFT, padx=(0, 8))
        ttk.Checkbutton(mods, text="Ctrl", variable=self.ctrl_var).pack(
            side=tk.LEFT, padx=(0, 8))

        ttk.Label(tab, text="Haz clic en la pantalla y escribe con el teclado "
                           "del PC.\n"
                           "El eco local (host) de arriba viene activado: lo "
                           "que tecleas se devuelve a la terminal y se ve en "
                           "pantalla, como si la computadora hiciera eco.\n"
                           "Si lo desactivas, usa la pestana Entrada para "
                           "enviar texto del host.\n"
                           "Caps Lock del terminal se controla con el boton "
                           "Bloq Mayus de arriba.\n"
                           "Flechas: ESC A/B/D/C. PF1-3: ESC P/Q/R. "
                           "Print Screen: volcado a impresora.",
                  style="Small.TLabel", justify=tk.LEFT, wraplength=390).pack(
                      anchor=tk.W, pady=(10, 0))

        ttk.Label(tab, text="Particularidades del firmware:", style="Small.TLabel").pack(
            anchor=tk.W, pady=(10, 2))
        ttk.Label(tab, text=(
            "- Caps Lock ON ignora Shift en las letras (produce mayusculas).\n"
            "- Shift+0 produce '0', no '='.\n"
            "- Shift+4 produce '¤', no '$' (adaptacion cubana).\n"
            "- El buffer de teclado admite 51 caracteres y usa XOFF/XON.\n"
            "- El parser de ESC tiene un corrimiento: las letras M-U no llegan\n"
            "  a su rutina. Sus funciones se alcanzan con V-Z, [ \\ ] ^ _ y a-d.\n"
            "  En particular: ESC b = reset suave, ESC c/d = parpadeo on/off."),
            style="Small.TLabel", justify=tk.LEFT, wraplength=390).pack(
                anchor=tk.W)

    def _build_log_tab(self):
        tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(tab, text="Registros")

        ttk.Label(tab, text="UART TX (terminal -> host):").pack(anchor=tk.W)
        self.tx_text = scrolledtext.ScrolledText(
            tab, height=8, width=50, font=("Consolas", 9),
            bg="#0a0d10", fg="#9fe0b0", insertbackground="#9fe0b0")
        self.tx_text.pack(fill=tk.BOTH, expand=True, pady=(2, 4))

        ttk.Label(tab, text="UART RX (host -> terminal):").pack(anchor=tk.W)
        self.rx_text = scrolledtext.ScrolledText(
            tab, height=8, width=50, font=("Consolas", 9),
            bg="#0a0d10", fg="#90c8e0", insertbackground="#90c8e0")
        self.rx_text.pack(fill=tk.BOTH, expand=True, pady=(2, 4))

        ttk.Label(tab, text="Impresora (puerto 0x6D):").pack(anchor=tk.W)
        self.prn_text = scrolledtext.ScrolledText(
            tab, height=6, width=50, font=("Consolas", 9),
            bg="#0a0d10", fg="#e0d090", insertbackground="#e0d090")
        self.prn_text.pack(fill=tk.BOTH, expand=True, pady=(2, 4))

        row = ttk.Frame(tab)
        row.pack(fill=tk.X)
        ttk.Button(row, text="Limpiar registros",
                   command=self._clear_logs).pack(side=tk.LEFT)

    # -------------------------------------------------------- comunicaciones
    def _build_comm_tab(self):
        tab = ttk.Frame(self.notebook, padding=6)
        self.notebook.add(tab, text="Comunicaciones")
        self.comm_tab = tab

        state_row = ttk.Frame(tab)
        state_row.pack(fill=tk.X)
        self.comm_dot = tk.Canvas(state_row, width=10, height=10,
                                  bg="#101418", highlightthickness=0)
        self.comm_dot.pack(side=tk.LEFT, padx=(0, 5))
        self.comm_dot_id = self.comm_dot.create_oval(
            1, 1, 9, 9, fill="#46525b", outline="")
        self.comm_status_var = tk.StringVar(value="Sin conexion")
        ttk.Label(state_row, textvariable=self.comm_status_var,
                  style="Small.TLabel").pack(side=tk.LEFT)
        self.comm_count_var = tk.StringVar(value="TX 0  RX 0")
        ttk.Label(state_row, textvariable=self.comm_count_var,
                  style="Small.TLabel").pack(side=tk.RIGHT)

        kind_row = ttk.Frame(tab)
        kind_row.pack(fill=tk.X, pady=(6, 2))
        self.comm_kind_var = tk.StringVar(value="COM")
        self.comm_kind_com = ttk.Radiobutton(
            kind_row, text="COM", value="COM", variable=self.comm_kind_var,
            command=self._comm_kind_changed)
        self.comm_kind_com.pack(side=tk.LEFT, padx=(0, 10))
        self.comm_kind_ws = ttk.Radiobutton(
            kind_row, text="WebSocket", value="WS",
            variable=self.comm_kind_var, command=self._comm_kind_changed)
        self.comm_kind_ws.pack(side=tk.LEFT)

        self.comm_frames = ttk.Frame(tab)
        self.comm_frames.pack(fill=tk.X)

        # --- COM ---------------------------------------------------------
        self.comm_com_frame = ttk.LabelFrame(self.comm_frames,
                                             text="Puerto COM", padding=4)
        grid = ttk.Frame(self.comm_com_frame)
        grid.pack(fill=tk.X)
        ttk.Label(grid, text="Puerto").grid(row=0, column=0, sticky=tk.W)
        self.comm_port_var = tk.StringVar()
        self.comm_port_combo = ttk.Combobox(
            grid, textvariable=self.comm_port_var, width=12)
        self.comm_port_combo.grid(row=0, column=1, sticky="ew", padx=(4, 4))
        self.comm_refresh_btn = ttk.Button(
            grid, text="Actualizar", command=self._comm_refresh_ports)
        self.comm_refresh_btn.grid(row=0, column=2, sticky="ew")

        ttk.Label(grid, text="Velocidad").grid(row=1, column=0, sticky=tk.W,
                                               pady=(4, 0))
        self.comm_baud_var = tk.StringVar(value=str(DEFAULT_BAUD))
        self.comm_baud_combo = ttk.Combobox(
            grid, textvariable=self.comm_baud_var, width=8, state="readonly",
            values=("300", "600", "1200", "2400", "4800", "9600"))
        self.comm_baud_combo.grid(row=1, column=1, sticky="w", padx=(4, 4),
                                  pady=(4, 0))
        ttk.Label(grid, text="8N1 por defecto; XON/XOFF manual").grid(
            row=1, column=2, sticky=tk.W, pady=(4, 0))

        ttk.Label(grid, text="Bits").grid(row=2, column=0, sticky=tk.W,
                                          pady=(4, 0))
        self.comm_bits_var = tk.StringVar(value="8")
        self.comm_bits_combo = ttk.Combobox(
            grid, textvariable=self.comm_bits_var, width=4, state="readonly",
            values=("8", "7"))
        self.comm_bits_combo.grid(row=2, column=1, sticky="w", padx=(4, 4),
                                  pady=(4, 0))
        ttk.Label(grid, text="Datos").grid(row=2, column=2, sticky=tk.W,
                                           pady=(4, 0))
        ttk.Label(grid, text="Paridad").grid(row=3, column=0, sticky=tk.W,
                                             pady=(4, 0))
        self.comm_parity_var = tk.StringVar(value="N")
        self.comm_parity_combo = ttk.Combobox(
            grid, textvariable=self.comm_parity_var, width=4, state="readonly",
            values=("N", "E", "O"))
        self.comm_parity_combo.grid(row=3, column=1, sticky="w", padx=(4, 4),
                                    pady=(4, 0))
        ttk.Label(grid, text="N = sin paridad").grid(row=3, column=2,
                                                     sticky=tk.W, pady=(4, 0))
        ttk.Label(grid, text="Parada").grid(row=4, column=0, sticky=tk.W,
                                            pady=(4, 0))
        self.comm_stop_var = tk.StringVar(value="1")
        self.comm_stop_combo = ttk.Combobox(
            grid, textvariable=self.comm_stop_var, width=4, state="readonly",
            values=("1", "2"))
        self.comm_stop_combo.grid(row=4, column=1, sticky="w", padx=(4, 4),
                                  pady=(4, 0))
        ttk.Label(grid, text="El adaptador no toca el nucleo").grid(
            row=4, column=2, sticky=tk.W, pady=(4, 0))
        grid.columnconfigure(1, weight=1)

        # --- WebSocket ---------------------------------------------------
        self.comm_ws_frame = ttk.LabelFrame(self.comm_frames,
                                            text="WebSocket", padding=4)
        wgrid = ttk.Frame(self.comm_ws_frame)
        wgrid.pack(fill=tk.X)
        self.comm_role_var = tk.StringVar(value="client")
        self.comm_role_client = ttk.Radiobutton(
            wgrid, text="Cliente", value="client",
            variable=self.comm_role_var, command=self._comm_role_changed)
        self.comm_role_client.grid(row=0, column=0, sticky=tk.W)
        self.comm_role_server = ttk.Radiobutton(
            wgrid, text="Servidor", value="server",
            variable=self.comm_role_var, command=self._comm_role_changed)
        self.comm_role_server.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))

        self.comm_host_label = ttk.Label(wgrid, text="Host / IP")
        self.comm_host_label.grid(row=1, column=0, sticky=tk.W, pady=(4, 0))
        self.comm_host_var = tk.StringVar(value=DEFAULT_HOST)
        self.comm_host_entry = ttk.Entry(
            wgrid, textvariable=self.comm_host_var, width=18)
        self.comm_host_entry.grid(row=1, column=1, columnspan=2, sticky="ew",
                                  padx=(4, 0), pady=(4, 0))
        ttk.Label(wgrid, text="Puerto").grid(row=2, column=0, sticky=tk.W,
                                             pady=(4, 0))
        self.comm_port_ws_var = tk.StringVar(value=str(DEFAULT_PORT))
        self.comm_port_ws_spin = tk.Spinbox(
            wgrid, from_=1, to=65535, width=7, textvariable=self.comm_port_ws_var)
        self.comm_port_ws_spin.grid(row=2, column=1, sticky="w", padx=(4, 0),
                                    pady=(4, 0))
        ttk.Label(wgrid, text="Ruta").grid(row=2, column=2, sticky=tk.W,
                                           padx=(8, 0), pady=(4, 0))
        self.comm_path_var = tk.StringVar(value=DEFAULT_PATH)
        self.comm_path_entry = ttk.Entry(
            wgrid, textvariable=self.comm_path_var, width=10)
        self.comm_path_entry.grid(row=2, column=3, sticky="ew", padx=(4, 0),
                                  pady=(4, 0))
        ttk.Label(wgrid, text="Token").grid(row=3, column=0, sticky=tk.W,
                                            pady=(4, 0))
        self.comm_token_var = tk.StringVar()
        self.comm_token_entry = ttk.Entry(
            wgrid, textvariable=self.comm_token_var, width=18, show="*")
        self.comm_token_entry.grid(row=3, column=1, columnspan=3, sticky="ew",
                                   padx=(4, 0), pady=(4, 0))

        self.comm_tls_var = tk.BooleanVar(value=False)
        self.comm_tls_check = ttk.Checkbutton(
            wgrid, text="TLS (wss://)", variable=self.comm_tls_var,
            command=self._comm_role_changed)
        self.comm_tls_check.grid(row=4, column=0, columnspan=2, sticky=tk.W,
                                 pady=(4, 0))
        self.comm_verify_var = tk.BooleanVar(value=True)
        self.comm_verify_check = ttk.Checkbutton(
            wgrid, text="Verificar certificado (cliente)",
            variable=self.comm_verify_var)
        self.comm_verify_check.grid(row=4, column=2, columnspan=2, sticky=tk.W,
                                    pady=(4, 0))

        ttk.Label(wgrid, text="Cert. TLS").grid(row=5, column=0, sticky=tk.W,
                                                pady=(4, 0))
        self.comm_cert_var = tk.StringVar()
        self.comm_cert_entry = ttk.Entry(
            wgrid, textvariable=self.comm_cert_var, width=18)
        self.comm_cert_entry.grid(row=5, column=1, columnspan=3, sticky="ew",
                                  padx=(4, 0), pady=(4, 0))
        ttk.Label(wgrid, text="Clave TLS").grid(row=6, column=0, sticky=tk.W,
                                                pady=(4, 0))
        self.comm_key_var = tk.StringVar()
        self.comm_key_entry = ttk.Entry(
            wgrid, textvariable=self.comm_key_var, width=18)
        self.comm_key_entry.grid(row=6, column=1, columnspan=3, sticky="ew",
                                 padx=(4, 0), pady=(4, 0))
        self.comm_ws_hint_var = tk.StringVar()
        ttk.Label(wgrid, textvariable=self.comm_ws_hint_var,
                  style="Small.TLabel", wraplength=370,
                  justify=tk.LEFT).grid(row=7, column=0, columnspan=4,
                                        sticky=tk.W, pady=(5, 0))
        wgrid.columnconfigure(1, weight=1)
        wgrid.columnconfigure(3, weight=1)

        # --- botones y registro -----------------------------------------
        btn_row = ttk.Frame(tab)
        btn_row.pack(fill=tk.X, pady=(5, 2))
        self.comm_toggle_btn = ttk.Button(
            btn_row, text="Conectar", command=self._comm_toggle)
        self.comm_toggle_btn.pack(side=tk.LEFT)
        ttk.Button(btn_row, text="Limpiar registro",
                   command=self._comm_clear_log).pack(side=tk.LEFT, padx=(4, 0))

        ttk.Label(tab, text="Registro de conexion:",
                  style="Small.TLabel").pack(anchor=tk.W, pady=(4, 1))
        self.comm_log_text = scrolledtext.ScrolledText(
            tab, height=8, width=50, font=("Consolas", 9),
            bg="#0a0d10", fg="#c8d8e8", insertbackground="#c8d8e8")
        self.comm_log_text.pack(fill=tk.BOTH, expand=True)

        self.comm_note_var = tk.StringVar(
            value="COM y WebSocket son excluyentes. Al conectar se desactiva "
                  "el eco local y se restaura al desconectar. La terminal no "
                  "se reinicia. Sin transporte, el emulador sigue igual.")
        ttk.Label(tab, textvariable=self.comm_note_var, style="Small.TLabel",
                  wraplength=390, justify=tk.LEFT).pack(anchor=tk.W,
                                                        pady=(6, 0))

        self._comm_kind_changed()
        self._comm_role_changed()
        self._comm_refresh_ports()
        self._comm_update()

    def _comm_kind_changed(self):
        if self.comm_kind_var.get() == "COM":
            self.comm_ws_frame.pack_forget()
            self.comm_com_frame.pack(fill=tk.X)
        else:
            self.comm_com_frame.pack_forget()
            self.comm_ws_frame.pack(fill=tk.X)

    def _comm_role_changed(self):
        server = self.comm_role_var.get() == "server"
        self.comm_host_label.configure(
            text="Escuchar en" if server else "Host / IP")
        self.comm_ws_hint_var.set(
            "Servidor: expone la linea del emulador y acepta un cliente. "
            "Use 127.0.0.1 para local o 0.0.0.0 para LAN con token y TLS."
            if server else
            "Cliente: se conecta a otro emulador, ComBridge u host compatible. "
            "La IP y el puerto son los del nodo remoto.")
        if server:
            self.comm_verify_check.state(["disabled"])
        else:
            self.comm_verify_check.state(["!disabled"])
        if self.comm_tls_var.get() and server:
            self.comm_cert_entry.state(["!disabled"])
            self.comm_key_entry.state(["!disabled"])
        else:
            self.comm_cert_entry.state(["disabled"])
            self.comm_key_entry.state(["disabled"])

    def _comm_refresh_ports(self):
        try:
            ports = SerialLink.list_ports()
        except Exception:
            ports = []
        values = [dev for dev, _ in ports]
        self.comm_port_combo.configure(values=values)
        if values and not self.comm_port_var.get():
            self.comm_port_var.set(values[0])
        if ports:
            self._comm_log("Puertos: " + ", ".join(
                "%s (%s)" % (d, desc) if desc else d for d, desc in ports))
        else:
            self._comm_log("No se encontraron puertos COM. Puede escribir "
                           "el nombre a mano (por ejemplo COM3).")

    def _comm_validate(self):
        kind = self.comm_kind_var.get()
        if kind == "COM":
            port = self.comm_port_var.get().strip()
            if not port:
                raise CommError("indique un puerto COM")
            try:
                baud = int(self.comm_baud_var.get())
                bits = int(self.comm_bits_var.get())
                stop = int(self.comm_stop_var.get())
            except ValueError:
                raise CommError("velocidad, bits o parada no validos")
            if not (300 <= baud <= 9600):
                raise CommError("la velocidad debe estar entre 300 y 9600")
            if bits not in (7, 8):
                raise CommError("los bits de datos deben ser 7 u 8")
            if stop not in (1, 2):
                raise CommError("los bits de parada deben ser 1 o 2")
            parity = self.comm_parity_var.get().upper()[:1]
            if parity not in ("N", "E", "O"):
                raise CommError("paridad no valida")
            return dict(kind="COM", port=port, baud=baud, bits=bits,
                        parity=parity, stop=stop)
        host = self.comm_host_var.get().strip()
        if not host:
            raise CommError("indique la IP o el nombre del host")
        try:
            port = int(self.comm_port_ws_var.get())
        except ValueError:
            raise CommError("puerto WebSocket no valido")
        if not (1 <= port <= 65535):
            raise CommError("el puerto debe estar entre 1 y 65535")
        path = self.comm_path_var.get().strip() or DEFAULT_PATH
        if not path.startswith("/"):
            path = "/" + path
        role = self.comm_role_var.get()
        tls = bool(self.comm_tls_var.get())
        cert = self.comm_cert_var.get().strip()
        key = self.comm_key_var.get().strip()
        if role == "server" and tls and (not cert or not key):
            raise CommError("para TLS en servidor indique certificado y clave")
        return dict(kind="WS", role=role, host=host, port=port, path=path,
                    token=self.comm_token_var.get(), tls=tls,
                    cert=cert, key=key,
                    verify=bool(self.comm_verify_var.get()))

    def _comm_toggle(self):
        if self.comm.is_running():
            self._comm_disconnect()
        else:
            self._comm_connect()

    def _comm_connect(self):
        try:
            cfg = self._comm_validate()
        except CommError as exc:
            self._comm_log("Error: %s" % exc)
            return

        # Guardar el eco y desactivarlo mientras dure la conexion.
        self.comm_echo_before = bool(self.echo_var.get())
        self.echo_var.set(False)
        self.vm.set_host_echo(False)
        self.echo_check.state(["disabled"])

        try:
            if cfg["kind"] == "COM":
                self.comm.connect_serial(
                    cfg["port"], cfg["baud"], cfg["bits"],
                    cfg["parity"], cfg["stop"])
            elif cfg["role"] == "client":
                self.comm.connect_ws_client(
                    cfg["host"], cfg["port"], cfg["path"], cfg["token"],
                    cfg["tls"], cfg["verify"])
            else:
                self.comm.connect_ws_server(
                    cfg["host"], cfg["port"], cfg["path"], cfg["token"],
                    cfg["tls"], cfg["cert"] or None, cfg["key"] or None)
        except Exception as exc:
            self.vm.set_host_echo(self.comm_echo_before)
            self.echo_var.set(self.comm_echo_before)
            self.echo_check.state(["!disabled"])
            self._comm_log("No se pudo conectar: %s" % exc)
            self._comm_update()
            return

        # No reenviar lo que la terminal transmitio antes de conectar.
        self.comm_tx_seen = len(self.vm.uart_tx)
        self._comm_log("Conectando: %s" % self.comm.kind)
        self._comm_set_controls(False)
        self._comm_update()

    def _comm_disconnect(self):
        if self.comm.is_running():
            self._comm_log("Desconectando...")
            self.comm.disconnect()
        self.vm.set_host_echo(self.comm_echo_before)
        self.echo_var.set(self.comm_echo_before)
        self.echo_check.state(["!disabled"])
        self._comm_set_controls(True)
        self._comm_update()

    def _comm_set_controls(self, enabled):
        state = "!disabled" if enabled else "disabled"
        for w in (self.comm_kind_com, self.comm_kind_ws,
                  self.comm_role_client, self.comm_role_server,
                  self.comm_refresh_btn, self.comm_tls_check):
            try:
                w.state([state])
            except tk.TclError:
                pass
        for w in (self.comm_port_combo, self.comm_baud_combo,
                  self.comm_bits_combo, self.comm_parity_combo,
                  self.comm_stop_combo, self.comm_host_entry,
                  self.comm_port_ws_spin, self.comm_path_entry,
                  self.comm_token_entry, self.comm_cert_entry,
                  self.comm_key_entry):
            try:
                w.configure(state="normal" if enabled else "disabled")
            except tk.TclError:
                pass
        if enabled:
            self.comm_baud_combo.configure(state="readonly")
            self.comm_bits_combo.configure(state="readonly")
            self.comm_parity_combo.configure(state="readonly")
            self.comm_stop_combo.configure(state="readonly")
            self._comm_role_changed()
        else:
            self.comm_verify_check.state(["disabled"])
            self.comm_cert_entry.state(["disabled"])
            self.comm_key_entry.state(["disabled"])

    def _comm_update(self):
        status = self.comm.status_text()
        self.comm_status_var.set(status)
        tx, rx = self.comm.counters()
        self.comm_count_var.set("TX %d  RX %d" % (tx, rx))
        running = self.comm.is_running()
        self.comm_toggle_btn.configure(
            text="Desconectar" if running else "Conectar")
        color = "#46525b"
        if self.comm.is_open():
            color = "#22c55e"
        elif running:
            color = "#f3c56a"
        try:
            self.comm_dot.itemconfigure(self.comm_dot_id, fill=color)
        except tk.TclError:
            pass

    def _comm_log(self, message):
        stamp = time.strftime("%H:%M:%S")
        self.comm_log_text.insert(tk.END, "[%s] %s\n" % (stamp, message))
        self.comm_log_text.see(tk.END)
        # Limitar el registro para que no crezca sin control.
        try:
            lines = int(self.comm_log_text.index("end-1c").split(".")[0])
            if lines > 500:
                self.comm_log_text.delete("1.0", "120.0")
        except (tk.TclError, ValueError):
            pass

    def _comm_clear_log(self):
        self.comm_log_text.delete("1.0", tk.END)

    def _comm_poll(self):
        data, events = self.comm.poll()
        for ev in events:
            self._comm_log(ev.line())
            if (ev.kind == "status" and
                    ("Conectado" in ev.message or
                     "Cliente conectado" in ev.message)):
                # Al abrir un enlace nuevo no se reproduce el TX anterior.
                self.comm_tx_seen = len(self.vm.uart_tx)
        if data:
            if len(self.host_queue) + len(data) > 65536:
                self._comm_log("RX descartado: cola del host llena (%d bytes)"
                               % len(data))
            else:
                self.host_queue.extend(data)

        if self.comm.is_open():
            tx = self.vm.uart_tx
            if len(tx) < self.comm_tx_seen:
                self.comm_tx_seen = 0
            if len(tx) > self.comm_tx_seen:
                chunk = bytes(tx[self.comm_tx_seen:self.comm_tx_seen + 256])
                if self.comm.send(chunk):
                    self.comm_tx_seen += len(chunk)

        if self.comm.link is not None and not self.comm.is_running():
            self._comm_log("El transporte se detuvo: %s"
                           % self.comm.status_text())
            self._comm_disconnect()
        self._comm_update()

    def _apply_comm_config(self):
        cfg = self.comm_config
        if not cfg:
            return
        kind = str(cfg.get("kind") or "COM").upper()
        if kind == "WS":
            self.comm_kind_var.set("WS")
            self.comm_role_var.set(str(cfg.get("role") or "client"))
            self.comm_host_var.set(str(cfg.get("host") or DEFAULT_HOST))
            self.comm_port_ws_var.set(str(cfg.get("port") or DEFAULT_PORT))
            self.comm_path_var.set(str(cfg.get("path") or DEFAULT_PATH))
            self.comm_token_var.set(str(cfg.get("token") or ""))
            self.comm_tls_var.set(bool(cfg.get("tls")))
            if cfg.get("verify") is not None:
                self.comm_verify_var.set(bool(cfg.get("verify")))
            self.comm_cert_var.set(str(cfg.get("cert") or ""))
            self.comm_key_var.set(str(cfg.get("key") or ""))
        else:
            self.comm_kind_var.set("COM")
            self.comm_port_var.set(str(cfg.get("port") or ""))
            self.comm_baud_var.set(str(cfg.get("baud") or DEFAULT_BAUD))
            self.comm_bits_var.set(str(cfg.get("bits") or 8))
            self.comm_parity_var.set(str(cfg.get("parity") or "N"))
            self.comm_stop_var.set(str(cfg.get("stop") or 1))
        self._comm_kind_changed()
        self._comm_role_changed()
        if cfg.get("connect"):
            self.root.after(300, self._comm_connect)

    # ------------------------------------------------------------- teclado
    def _bind_keys(self):
        self.screen_canvas.bind("<KeyPress>", self._on_key)
        self.screen_canvas.bind("<KeyRelease>", self._on_key_release)

    def _on_key_release(self, event):
        if event.keysym in ("Shift_L", "Shift_R"):
            self.shift_down = False
        elif event.keysym in ("Control_L", "Control_R"):
            self.ctrl_down = False

    def _on_key(self, event):
        ks = event.keysym
        if ks in ("Shift_L", "Shift_R"):
            self.shift_down = True
            return "break"
        if ks in ("Control_L", "Control_R"):
            self.ctrl_down = True
            return "break"
        if ks in ("Alt_L", "Alt_R", "Super_L", "Super_R"):
            return "break"

        shift = self.shift_down or bool(event.state & 0x0001)
        ctrl = self.ctrl_down or bool(event.state & 0x0004)

        if ks in SPECIAL:
            code, _ = SPECIAL[ks]
            self._press(code, shift=shift, ctrl=ctrl)
            return "break"

        ch = event.char
        if not ch:
            return "break"

        if ctrl and ch.isalpha():
            base = ch.lower()
            if base in KEYMAP:
                code, _ = KEYMAP[base]
                self._press(code, shift=False, ctrl=True)
                return "break"

        # Caracteres con Shift: se envia la tecla base + Shift.
        if ch in SHIFTED:
            base = SHIFTED[ch]
            code, _ = KEYMAP[base]
            self._press(code, shift=True)
            return "break"

        # Letras mayusculas: base minuscula + Shift.
        if ch.isalpha() and ch.isupper():
            base = ch.lower()
            if base in KEYMAP:
                code, _ = KEYMAP[base]
                self._press(code, shift=True)
                return "break"

        if ch in KEYMAP:
            code, sh = KEYMAP[ch]
            self._press(code, shift=sh)
            return "break"

        # Caracter no representable en el teclado del terminal: se ignora.
        return "break"

    def _press(self, code, shift=False, ctrl=False):
        if self.charset_mode:
            self._show_terminal()
        self.vm.caps_lock = bool(self.caps_var.get())
        self.vm.key_async(code, shift=shift, ctrl=ctrl)
        # El pump de la GUI atendera la IRQ; no bloqueamos.
        self._pump_once(8000)

    def _pump_once(self, ticks=20000):
        self.vm.pump(ticks)

    # ------------------------------------------------------------- entrada
    def _send_entry(self):
        text = self.input_entry.get()
        if text:
            self._send_host(text)
            self.input_entry.delete(0, tk.END)

    def _send_host(self, data):
        if self.charset_mode:
            self._show_terminal()
        if isinstance(data, str):
            # La entrada de texto es para la UART, no para la matriz de teclas.
            # Se envia en Latin-1; para cirilico se puede usar el teclado.
            data = data.encode("latin-1", errors="replace")
        self.host_queue.extend(data)
        self.input_entry.focus_set()

    def _send_cursor(self):
        try:
            row = int(self.row_spin.get()) & 0xFF
            col = int(self.col_spin.get()) & 0xFF
        except ValueError:
            return
        row = min(row, 23)
        col = min(col, 79)
        self._send_host(bytes([0x1B, 0x59, 0x20 + row, 0x20 + col]))

    # ------------------------------------------------------------- ajustes
    def _change_variant(self):
        variant = "cyrillic" if "Cir" in self.variant_var.get() else "latin"
        if variant != self.variant:
            self.variant = variant
            self._reset()

    def _change_phosphor(self):
        name = self.phos_var.get()
        self.phosphor = next(k for n, k in PHOSPHOR_NAMES if n == name)
        self._update_screen(force=True)

    def _change_scale(self):
        try:
            self.scale = max(1, min(3, int(self.scale_var.get())))
        except ValueError:
            self.scale = 1
        self._update_screen(force=True)

    def _toggle_caps(self):
        self.vm.caps_lock = bool(self.caps_var.get())

    def _toggle_echo(self):
        if self.comm.is_running():
            # El eco local se desactiva mientras hay un host externo.
            self.echo_var.set(False)
            self.vm.set_host_echo(False)
            return
        self.vm.set_host_echo(bool(self.echo_var.get()))

    def _show_charsets(self):
        """Vista de demostracion con los dos bancos de 128 glifos."""
        self.charset_mode = True
        self.vm.fill_charset_demo()
        self.last_screen_key = None
        self._update_screen(force=True)
        self.status_var.set("Vista de conjuntos: banco 0 latino/ASCII y "
                            "banco 1 cirilico KOI-7 N2 (demostracion)")

    def _show_terminal(self):
        """Vuelve a la pantalla normal de un solo banco."""
        self.charset_mode = False
        self.vm.clear_showcase()
        self.vm.send("\x1bE")
        self.vm.send("\x1bH")
        self.last_screen_key = None
        self._update_screen(force=True)

    def _reset(self):
        self.charset_mode = False
        self.vm = CM7213(variant=self.variant,
                         host_echo=bool(self.echo_var.get()))
        self.vm.caps_lock = bool(self.caps_var.get())
        self.vm.boot()
        self.vm.set_variant(self.variant)
        self.host_queue.clear()
        self.comm_tx_seen = 0
        self.flow_stopped = False
        self.tx_seen = 0
        self.rx_seen = 0
        self.prn_seen = 0
        self.last_screen_key = None
        self._update_screen(force=True)

    # --------------------------------------------------------------- ciclo
    def _tick(self):
        if not self.running:
            return
        now = time.perf_counter()
        dt = now - self.last_time
        self.last_time = now
        if dt > 0.25:
            dt = 0.25

        # Un latido de video por frame (60 o 50 Hz).
        self.frame_accum += dt
        period = 1.0 / self.vm.frame_hz
        frames = 0
        while self.frame_accum >= period and frames < 4:
            if self.vm.has_dirty_rows():
                self.vm.request_video()
            self.frame_accum -= period
            frames += 1

        # Comunicaciones externas: recibir, enviar y actualizar estado.
        self._comm_poll()

        # Alimentar la UART respetando el flujo.
        self._feed_host()
        self.vm.pump(self.cycles_per_frame)

        # Parpadeo del cursor (el 8275 lo hace a frame/16).
        if now - self.last_blink >= 0.45:
            self.cursor_phase = not self.cursor_phase
            self.last_blink = now

        self._drain_logs()
        self._update_screen()
        self._update_status()
        self.root.after(8, self._tick)

    def _feed_host(self):
        # Red de seguridad del host: si el terminal envio XOFF y el XON se
        # pierde, reanudar cuando el buffer haya bajado. El firmware pasa
        # siempre por 10 al consumir de uno en uno, asi que esto no corrige
        # un bug del BIOS, sino una posible perdida en el camino del host.
        if self.flow_stopped:
            if (time.perf_counter() - self.flow_stop_time > 0.6 and
                    self.vm.m.memory[0x1033] < 12):
                self.flow_stopped = False
            else:
                return
        # 8 bytes cada 8 ms equivalen a 1000 B/s, suficiente para 9600
        # baudios (960 B/s) sin bloquear el bucle de Tkinter.
        sent = 0
        while (self.host_queue and sent < 8 and
               len(self.vm.uart_rx) < 16):
            b = self.host_queue.pop(0)
            self.vm.send_async(bytes([b]))
            sent += 1

    def _drain_logs(self):
        # UART TX
        tx = self.vm.uart_tx
        if len(tx) > self.tx_seen:
            new = tx[self.tx_seen:]
            self.tx_seen = len(tx)
            text = "".join(self._visible_byte(b) for b in new)
            self.tx_text.insert(tk.END, text)
            self.tx_text.see(tk.END)
            for b in new:
                v = b & 0x7F
                if v == 0x13:
                    self.flow_stopped = True
                    self.flow_stop_time = time.perf_counter()
                elif v == 0x11:
                    self.flow_stopped = False
        # UART RX (incluye el eco del host y el texto de la pestana Entrada)
        rx = self.vm.uart_rx_log
        if len(rx) > self.rx_seen:
            new = rx[self.rx_seen:]
            self.rx_seen = len(rx)
            text = "".join(self._visible_byte(b) for b in new)
            self.rx_text.insert(tk.END, text)
            self.rx_text.see(tk.END)
        # Impresora
        prn = self.vm.printer
        if len(prn) > self.prn_seen:
            new = prn[self.prn_seen:]
            self.prn_seen = len(prn)
            text = "".join(self._visible_byte(b) for b in new)
            self.prn_text.insert(tk.END, text)
            self.prn_text.see(tk.END)

    @staticmethod
    def _visible_byte(b):
        b &= 0xFF
        if b == 0x0D:
            return "\n"
        if b == 0x0A:
            return ""
        if 0x20 <= b < 0x7F:
            return chr(b)
        if b == 0x1B:
            return "<ESC>"
        return "<%02X>" % b

    def _clear_logs(self):
        self.tx_text.delete("1.0", tk.END)
        self.rx_text.delete("1.0", tk.END)
        self.prn_text.delete("1.0", tk.END)
        self.tx_seen = len(self.vm.uart_tx)
        self.rx_seen = len(self.vm.uart_rx_log)
        self.prn_seen = len(self.vm.printer)

    # -------------------------------------------------------------- pantalla
    def _screen_key(self):
        # Huella barata de VRAM + cursor + variante + parpadeo + modo demo.
        vram = bytes(self.vm.m.memory[0x1080:0x1800])
        w = max(1, self.screen_canvas.winfo_width())
        h = max(1, self.screen_canvas.winfo_height())
        return (vram, tuple(self.vm.crtc_cursor), self.vm.font_bank,
                self.cursor_phase, self.scan_var.get(), self.phosphor,
                self.scale, self.charset_mode, w, h,
                tuple(sorted((self.vm.row_banks or {}).items())))

    def _update_screen(self, force=False):
        key = self._screen_key()
        if not force and key == self.last_screen_key:
            return
        self.last_screen_key = key
        # Imagen logica entrelazada (640x480 a 60 Hz, 640x576 a 50 Hz).
        img = self.vm.screen_image(
            scale=1,
            phosphor=self.phosphor,
            cursor_on=self.cursor_phase,
            scanlines=self.scan_var.get(),
            interlaced=True)
        # Estirar al area negra disponible de la seccion izquierda.
        w = max(1, self.screen_canvas.winfo_width())
        h = max(1, self.screen_canvas.winfo_height())
        if w > 1 and h > 1:
            img = img.resize((w, h), Image.NEAREST)
        self.photo = ImageTk.PhotoImage(img)
        self.screen_canvas.delete("all")
        self.screen_canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)

    def _update_status(self):
        self.status_var.set(self.vm.status_line() +
                            "  KB=%d  RX=%d" % (
                                self.vm.m.memory[0x1033],
                                len(self.vm.uart_rx)))
        if self.flow_stopped:
            self.flow_var.set("XOFF: host detenido")
        elif self.host_queue:
            self.flow_var.set("Enviando %d bytes..." % len(self.host_queue))
        else:
            self.flow_var.set("")

    # ------------------------------------------------------------- captura
    def _demo_and_capture(self):
        self.vm.send("\x1bE")
        self.vm.send("CID-7205 (SM-7213)  EMULADOR\r\n")
        self.vm.send("80x24  8x10  8275+8279+8251\r\n")
        self.vm.send("Z80  BIOS 2716_95  FONT 2716_G\r\n")
        self.vm.send("\x1bF")
        self.vm.send(bytes(range(0x5F, 0x7F)))
        self.vm.send("\x1bG")
        self.vm.send(b"\x1bY" + bytes([0x20 + 4, 0x20 + 0]))
        self.vm.send("HOLA, MUNDO!  CURSOR EN 4,0\r\n")
        self.vm.send(b"\x1bY" + bytes([0x20 + 6, 0x20 + 10]))
        self.vm.send("ESC Y MUEVE EL CURSOR.\r\n")
        # Despues de la intro se muestran los dos bancos de caracteres.
        self.root.after(1200, self._demo_charsets)

    def _demo_charsets(self):
        # Guardar la pantalla de intro antes de sustituirla por la tabla.
        try:
            self.vm.screen_image(
                scale=self.scale, phosphor=self.phosphor,
                cursor_on=self.cursor_phase,
                scanlines=self.scan_var.get()).save(
                    os.path.join(HERE, "captura_intro.png"))
        except Exception as exc:
            print("No se pudo guardar la intro:", exc)
        self._show_charsets()
        self.root.after(1000, self._capture_and_close)

    def _capture_and_close(self):
        try:
            # Asegurar que la ventana esta delante antes de capturar.
            self.root.lift()
            self.root.attributes("-topmost", True)
            self.root.focus_force()
            self.root.update_idletasks()
            self.root.update()
            time.sleep(0.35)
            self.root.update()
            x = self.root.winfo_rootx()
            y = self.root.winfo_rooty()
            w = self.root.winfo_width()
            h = self.root.winfo_height()
            img = ImageGrab.grab(bbox=(x, y, x + w, y + h))
            if self.screenshot_path:
                img.save(self.screenshot_path)
                print("Captura de ventana:", self.screenshot_path)
            screen = self.vm.screen_image(
                scale=self.scale, phosphor=self.phosphor,
                cursor_on=self.cursor_phase, scanlines=self.scan_var.get())
            screen_path = os.path.join(HERE, "captura_pantalla.png")
            screen.save(screen_path)
            print("Captura de pantalla:", screen_path)
        except Exception as exc:
            print("No se pudo capturar:", exc)
        finally:
            self.running = False
            try:
                self.comm.disconnect()
            except Exception:
                pass
            self.root.destroy()

    def _on_close(self):
        self.running = False
        try:
            self.comm.disconnect()
        except Exception:
            pass
        self.root.destroy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", choices=("latin", "cyrillic"),
                    default="latin")
    ap.add_argument("--phosphor", choices=tuple(PHOSPHORS),
                    default="green")
    ap.add_argument("--scale", type=int, default=1, choices=(1, 2, 3))
    ap.add_argument("--screenshot", default=None,
                    help="abre la ventana, ejecuta una demo y guarda una captura")
    ap.add_argument("--com", default=None,
                    help="preselecciona un puerto COM (por ejemplo COM3)")
    ap.add_argument("--baud", type=int, default=DEFAULT_BAUD,
                    help="velocidad del puerto COM (300-9600)")
    ap.add_argument("--ws", default=None,
                    help="preselecciona un WebSocket cliente: ws://host:puerto/ruta")
    ap.add_argument("--ws-server", default=None,
                    help="preselecciona un servidor WebSocket: host:puerto[/ruta]")
    ap.add_argument("--token", default="",
                    help="token del WebSocket (opcional)")
    ap.add_argument("--tls-cert", default="",
                    help="certificado TLS para el servidor WebSocket")
    ap.add_argument("--tls-key", default="",
                    help="clave TLS para el servidor WebSocket")
    ap.add_argument("--connect", action="store_true",
                    help="conecta el transporte preseleccionado al arrancar")
    args = ap.parse_args()

    if args.com and (args.ws or args.ws_server):
        ap.error("use --com o --ws/--ws-server, no ambos")
    comm_config = None
    if args.com:
        comm_config = dict(kind="COM", port=args.com, baud=args.baud,
                           connect=args.connect)
    elif args.ws:
        host, port, path, tls = parse_ws_uri(args.ws)
        comm_config = dict(kind="WS", role="client", host=host, port=port,
                           path=path, tls=tls, token=args.token,
                           connect=args.connect)
    elif args.ws_server:
        text = args.ws_server if "://" in args.ws_server else "ws://" + args.ws_server
        host, port, path, tls = parse_ws_uri(text)
        comm_config = dict(kind="WS", role="server", host=host, port=port,
                           path=path, tls=tls, token=args.token,
                           cert=args.tls_cert, key=args.tls_key,
                           connect=args.connect)

    root = tk.Tk()
    app = TerminalGUI(root, variant=args.variant, phosphor=args.phosphor,
                      scale=args.scale, screenshot=args.screenshot,
                      comm_config=comm_config)
    root.deiconify()
    root.lift()
    try:
        root.focus_force()
    except tk.TclError:
        pass
    root.mainloop()


if __name__ == "__main__":
    main()
