#!/usr/bin/env python3
"""Minimal CM-7213 boot harness using the 'z80' Python package.
This is a diagnostic tool: it boots the BIOS, injects UART characters,
and dumps the video RAM as text. It is not a complete hardware emulator.
"""
import os, sys, time
from z80 import Z80Machine

ROM_PATH = r"C:\USER\download\Cuba_CM_7213.01\Cuba_CM_7213.01\2716_95.BIN"
CHARGEN_PATH = r"C:\USER\download\Cuba_CM_7213.01\Cuba_CM_7213.01\2716_G.BIN"

class CM7213:
    def __init__(self):
        self.rom = open(ROM_PATH, "rb").read()
        self.chargen = open(CHARGEN_PATH, "rb").read()
        self.m = Z80Machine()
        self.m.set_memory_block(0x0000, self.rom)
        # clear RAM
        for a in range(0x1000, 0x1800):
            self.m.memory[a] = 0
        # port state
        self.port6c = 0x01       # bit0=1: UART no parity; bit6=0; bit7=0
        self.port6e = 0x00       # bit3=0 Latin; bit0=1 printer not ready
        self.port6f = 0x00
        self.port75 = 0x00
        self.port3d = 0x00
        self.uart_rx = []
        self.uart_tx = []
        self.printer = []
        self.local_out = []
        self.crtc = {"cmd": None, "params": [], "cursor": (0,0)}
        self.video_irq_pending = False
        self.uart_irq_pending = False
        self.kbd_irq_pending = False
        self.keys = []  # queue of (rawcode, modifiers)
        self.m.set_input_callback(self.inp)
        self.m.set_output_callback(self.out)
        self.m.set_get_int_vector_callback(lambda: 0xFF)  # RST 38
        self.m.set_breakpoint(0x00D3)
        self.m.pc = 0
        self.steps = 0

    def inp(self, port):
        p = port & 0xFF
        if p == 0x3D:
            return self.port3d
        if p == 0x5C:
            return self.uart_rx.pop(0) if self.uart_rx else 0x00
        if p == 0x5D:
            # bit0 TxRDY, bit1 RxRDY, bits 2-5 errors
            v = 0x01
            if self.uart_rx:
                v |= 0x02
            return v
        if p == 0x6C:
            v = self.port6c & 0x3F
            if self.uart_irq_pending: v |= 0x40
            if self.video_irq_pending: v |= 0x80
            return v
        if p == 0x6E:
            return self.port6e
        if p == 0x74:
            if self.keys:
                return self.keys[0][0]
            return 0x00
        if p == 0x75:
            return self.port75
        return 0xFF

    def out(self, port, value):
        p = port & 0xFF
        v = value & 0xFF
        if p == 0x3C:
            self.crtc["params"].append(v)
            if self.crtc["cmd"] == 0x80 and len(self.crtc["params"]) >= 2:
                self.crtc["cursor"] = (self.crtc["params"][-1], self.crtc["params"][-2])
        elif p == 0x3D:
            self.crtc["cmd"] = v
            if v != 0x80:
                self.crtc["params"] = []
        elif p == 0x5C:
            self.uart_tx.append(v)
        elif p == 0x5D:
            pass
        elif p == 0x6D:
            self.printer.append(v)
        elif p == 0x6E:
            self.port6e = v
        elif p == 0x6F:
            self.port6f = v
        elif p == 0x75:
            self.port75 = v
        elif p == 0x7B:
            self.local_out.append(v)
        else:
            pass

    def run_to_main(self, max_inst=2000000):
        n = 0
        while n < max_inst:
            ev = self.m.run()
            if self.m.pc == 0x00D3:
                return True
            n += 1
        return False

    def irq(self, kind):
        if kind == "video":
            self.video_irq_pending = True
        elif kind == "uart":
            self.uart_irq_pending = True
        elif kind == "kbd":
            self.kbd_irq_pending = True
        self.m.on_handle_active_int()
        if kind == "video":
            self.video_irq_pending = False
        elif kind == "uart":
            self.uart_irq_pending = False
        elif kind == "kbd":
            self.kbd_irq_pending = False

    def send_char(self, ch):
        self.uart_rx.append(ch & 0x7F)
        self.irq("uart")
        self.run_to_main()

    def video_text(self):
        # Use row pointers from 0x1000 to map logical rows
        lines = []
        for row in range(24):
            ptr = self.m.memory[0x1000 + row]
            start = 0x1000 + ((ptr & 0x7F) << 4)
            chars = []
            for col in range(80):
                c = self.m.memory[start + col] & 0x7F
                if c < 0x20: c = 0x20
                if c == 0x7F: c = 0x20
                chars.append(chr(c))
            lines.append("".join(chars).rstrip())
        return "\n".join(lines)

if __name__ == "__main__":
    vm = CM7213()
    print("booting...")
    ok = vm.run_to_main()
    print("reached main:", ok, "pc", hex(vm.m.pc), "sp", hex(vm.m.sp))
    print("crtc", vm.crtc)
    print("port6f", hex(vm.port6f), "port6e", hex(vm.port6e))
    print("screen:")
    print(vm.video_text())
    # Inject a few characters from the host
    for ch in b"HELLO\r\n":
        vm.send_char(ch)
    print("after HELLO:")
    print(vm.video_text())
    print("uart_tx", bytes(vm.uart_tx).hex())
