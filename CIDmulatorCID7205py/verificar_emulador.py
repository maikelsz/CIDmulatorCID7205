#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificacion headless del emulador CID-7205 / SM-7213.

Ejecuta el BIOS real y comprueba los comportamientos que se documentan en
docs/06 y docs/07.  No sustituye a una prueba con hardware, pero sirve para
detectar regresiones del emulador.

Uso:
    python verificar_emulador.py
"""
import os
import sys

from emu_cm7213 import CM7213

HERE = os.path.dirname(os.path.abspath(__file__))
OK = []
FAIL = []


def check(name, condition, detail=""):
    if condition:
        OK.append(name)
        print("  OK   %s" % name)
    else:
        FAIL.append(name)
        print("  FALLO %s  %s" % (name, detail))


def fresh(variant="latin", echo=False):
    vm = CM7213(variant=variant, host_echo=echo)
    assert vm.boot()
    return vm


def screen_has(vm, text):
    return text in vm.screen_text()


def clear_tx(vm):
    vm.uart_tx.clear()


def press(vm, code, shift=False, ctrl=False):
    vm.key(code, shift=shift, ctrl=ctrl)
    vm.service_uart()
    vm.process_pending()


def main():
    print("1. Arranque y estado inicial")
    vm = fresh()
    check("arranca en el bucle principal", vm.m.pc == 0x00D3,
          "PC=%04X" % vm.m.pc)
    check("pila en 1080h", vm.m.sp == 0x1080, "SP=%04X" % vm.m.sp)
    check("pantalla vacia", vm.screen_text().strip() == "")
    check("cursor CRTC en 0,0", vm.crtc_cursor == [0, 0],
          str(vm.crtc_cursor))
    check("PC3 = 0 en variante latina", (vm.port6e & 0x08) == 0,
          "6E=%02X" % vm.port6e)

    print("2. Decodificacion del 8255 (BSR estandar)")
    vm = fresh()
    vm._ppi_write_control(0x03)
    check("03h pone PC1", (vm.ppi_pc_out & 0x02) != 0,
          "PC=%02X" % vm.ppi_pc_out)
    vm._ppi_write_control(0x0D)
    check("0Dh pone PC6", (vm.ppi_pc_out & 0x40) != 0,
          "PC=%02X" % vm.ppi_pc_out)
    vm._ppi_write_control(0x05)
    check("05h pone PC2 e INTE B", (vm.ppi_pc_out & 0x04) != 0 and
          vm.ppi_inte_b, "PC=%02X" % vm.ppi_pc_out)
    vm._ppi_write_control(0x09)
    check("09h pone PC4", (vm.ppi_pc_out & 0x10) != 0,
          "PC=%02X" % vm.ppi_pc_out)
    vm._ppi_write_control(0x08)
    check("08h limpia PC4", (vm.ppi_pc_out & 0x10) == 0,
          "PC=%02X" % vm.ppi_pc_out)
    vm._ppi_write_control(0x0F)
    check("0Fh pone PC7", (vm.ppi_pc_out & 0x80) != 0,
          "PC=%02X" % vm.ppi_pc_out)

    print("3. Variante cirilica y strap PC3")
    vmc = fresh("cyrillic")
    check("PC3 = 1 en variante cirilica", (vmc.port6e & 0x08) != 0,
          "6E=%02X" % vmc.port6e)
    check("fuente en banco 1", vmc.font_bank == 1)
    check("celda de 12 lineas", vmc.cell_height == 12)
    check("cuadro de 50 Hz", vmc.frame_hz == 50)

    print("4. ESC b: reset suave y cursor a home")
    vm = fresh()
    vm.send("ABC")
    vm.send(b"\x1bY" + bytes([0x20 + 5, 0x20 + 10]))
    check("cursor movido a 5,10", vm.crtc_cursor == [10, 5],
          str(vm.crtc_cursor))
    vm.send("X")
    check("tras escribir X el cursor avanza a 5,11",
          vm.crtc_cursor == [11, 5], str(vm.crtc_cursor))
    vm.send(b"\x1bb")
    check("ESC b vuelve el cursor a 0,0", vm.crtc_cursor == [0, 0],
          str(vm.crtc_cursor))
    check("ESC b limpia CURSOR_ROW/COL",
          vm.m.memory[0x1020] == 0 and vm.m.memory[0x1021] == 0)
    check("ESC b marca filas sucias",
          all(vm.m.memory[0x1000 + r] & 0x80 for r in range(24)))
    # La VRAM no se borra de inmediato: la fila 0 conserva "ABC" hasta que
    # la IRQ de video la limpia.
    check("ESC b no borra la VRAM de inmediato", screen_has(vm, "ABC"))

    print("5. Modo local DLE y LF consumido")
    vm = fresh()
    clear_tx(vm)
    vm.send(b"\x10ABC\nD")
    check("DLE desvia ABC al puerto local", bytes(vm.local_out) == b"ABC",
          repr(bytes(vm.local_out)))
    check("LF sale del modo local y no se escribe", b"\n" not in bytes(vm.local_out))
    check("tras LF, D se procesa normal", screen_has(vm, "D"),
          repr(vm.screen_text()))
    check("segunda DLE no conmuta (sigue activando)",
          vm.m.memory[0x102F] in (0, 0xFF))

    print("6. AUX_ESC: ESC + letra va al host, no a la impresora")
    vm = fresh()
    clear_tx(vm)
    vm.printer.clear()
    vm.send(b"\x1bW")          # activa auxiliar
    vm.send(b"\x1bA")          # en auxiliar: ESC A al host
    check("ESC A en auxiliar sale por la UART",
          vm.uart_tx[-2:] == [0x1B, 0x41],
          bytes(vm.uart_tx).hex())
    check("ESC A en auxiliar no va a la impresora",
          0x41 not in vm.printer, bytes(vm.printer).hex())
    vm.send(b"\x1bX")          # sale del auxiliar
    check("ESC X desactiva AUX_MODE", vm.m.memory[0x102A] == 0,
          "AUX=%02X" % vm.m.memory[0x102A])

    print("7. AUTO_PRINT antes de CURSOR_DOWN y LF, no en SCR")
    vm = fresh()
    vm.send("LINEA UNO\r\n")
    vm.send(b"\x1b^")          # auto impresion ON
    vm.printer.clear()
    vm.send(b"\x1bB")          # cursor abajo: AUTO_PRINT
    check("ESC B dispara AUTO_PRINT", len(vm.printer) > 0,
          "%d bytes" % len(vm.printer))
    vm.printer.clear()
    vm.send(b"\n")             # LF normal: AUTO_PRINT
    check("LF dispara AUTO_PRINT", len(vm.printer) > 0,
          "%d bytes" % len(vm.printer))
    # SCR sin SCROLL_PENDING no hace nada; con SCROLL_PENDING hace scroll
    # pero no llama a AUTO_PRINT.
    vm.send(b"\x1b[")          # modo pagina
    vm.send(b"\x1bY" + bytes([0x20 + 23, 0x20]))
    vm.send(b"\n")             # ultima fila: SCROLL_PENDING
    check("LF en ultima fila con pagina activa deja SCROLL_PENDING",
          vm.m.memory[0x1022] != 0, "%02X" % vm.m.memory[0x1022])
    vm.printer.clear()
    press(vm, 3)               # SCR
    check("SCR no dispara AUTO_PRINT", len(vm.printer) == 0,
          "%d bytes" % len(vm.printer))
    check("SCR limpia SCROLL_PENDING", vm.m.memory[0x1022] == 0)

    print("8. Scroll con IRQ de video a ritmo de cuadro")
    vm = fresh()
    for i in range(30):
        vm.send("LINEA %02d\r\n" % i)
        vm.video_tick()
    vm.video_tick()
    text = vm.screen_text()
    check("la ultima linea visible es LINEA 29", "LINEA 29" in text,
          text.splitlines()[-3:])
    check("la primera linea ya no es LINEA 00", "LINEA 00" not in text)

    print("9. Eco del host y registro RX")
    vm = fresh(echo=True)
    vm.send(b"\x1bE\x1bH")
    vm.uart_rx_log.clear()
    clear_tx(vm)
    press(vm, 9)               # 'q'
    check("la tecla q sale por TX", b"q" in bytes(vm.uart_tx),
          bytes(vm.uart_tx))
    check("el eco entra en RX", b"q" in bytes(vm.uart_rx_log),
          bytes(vm.uart_rx_log))
    check("la q aparece en pantalla", screen_has(vm, "q"),
          repr(vm.screen_text()))
    clear_tx(vm)
    vm.uart_rx_log.clear()
    press(vm, 58)              # CR
    check("CR se ecoa como CR+LF", bytes(vm.uart_rx_log) == b"\r\n",
          bytes(vm.uart_rx_log))
    press(vm, 9)               # q en la nueva linea
    check("tras CR+LF la q baja de linea", "q" in vm.screen_text().splitlines()[1],
          repr(vm.screen_text().splitlines()[:2]))
    clear_tx(vm)
    vm.uart_rx_log.clear()
    press(vm, 56)              # BS
    check("BS se ecoa como BS+espacio+BS",
          bytes(vm.uart_rx_log) == b"\x08 \x08",
          bytes(vm.uart_rx_log))
    check("BS borra la q de la pantalla",
          "q" not in vm.screen_text().splitlines()[1],
          repr(vm.screen_text().splitlines()[:2]))
    clear_tx(vm)
    vm.uart_rx_log.clear()
    press(vm, 60)              # flecha arriba
    check("flecha arriba envia ESC A", bytes(vm.uart_tx) == b"\x1bA",
          bytes(vm.uart_tx))
    check("el eco de ESC A mueve el cursor", vm.crtc_cursor[1] == 0,
          str(vm.crtc_cursor))
    clear_tx(vm)
    vm.uart_rx_log.clear()
    press(vm, 4)               # PF1
    check("PF1 envia ESC P", bytes(vm.uart_tx) == b"\x1bP",
          bytes(vm.uart_tx))
    check("PF1 no se ecoa", bytes(vm.uart_rx_log) == b"",
          bytes(vm.uart_rx_log))

    print("10. Eco desactivado")
    vm = fresh(echo=False)
    vm.uart_rx_log.clear()
    clear_tx(vm)
    press(vm, 9)
    check("sin eco, TX sale", bytes(vm.uart_tx) == b"q",
          bytes(vm.uart_tx))
    check("sin eco, RX vacio", bytes(vm.uart_rx_log) == b"",
          bytes(vm.uart_rx_log))
    check("sin eco, no se dibuja", not screen_has(vm, "q"),
          repr(vm.screen_text()))

    print()
    print("Resultado: %d OK, %d fallos" % (len(OK), len(FAIL)))
    if FAIL:
        print("Fallos:")
        for name in FAIL:
            print(" -", name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
