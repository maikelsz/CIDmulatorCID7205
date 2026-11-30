#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas del ComBridge con un COM virtual loop://.

Uso:
    python probar_puente.py
"""
from __future__ import annotations

import socket
import sys
import threading
import time
import urllib.request

from comunicaciones import WebSocketLink
from puente_com import Bridge

OK = []
FAIL = []


def check(name, condition, detail=""):
    if condition:
        OK.append(name)
        print("  OK   %s" % name)
    else:
        FAIL.append(name)
        print("  FALLO %s  %s" % (name, detail))


def wait_until(fn, timeout=5.0, interval=0.02):
    end = time.time() + timeout
    while time.time() < end:
        if fn():
            return True
        time.sleep(interval)
    return False


def free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def main():
    from websockets.sync.server import serve

    port = free_port()
    bridge = Bridge("loop://", 9600, "/com", "clave", serve_html=True)
    bridge.open_serial("loop://", 9600)
    server = serve(bridge.handle, "127.0.0.1", port,
                   process_request=bridge.process_request)
    th = threading.Thread(target=server.serve_forever, daemon=True)
    th.start()
    time.sleep(0.2)

    print("1. HTML servido por el mismo puerto")
    try:
        with urllib.request.urlopen(
                "http://127.0.0.1:%d/" % port, timeout=3) as resp:
            body = resp.read()
            check("HTTP 200", resp.status == 200, str(resp.status))
            check("es el emulador", b"CID" in body and b"<html" in body.lower(),
                  str(len(body)))
    except Exception as exc:
        check("HTTP 200", False, str(exc))

    print("2. WebSocket y eco del COM virtual")
    client = WebSocketLink("client", "127.0.0.1", port, "/com",
                           token="clave", reconnect=False)
    try:
        client.start()
        check("cliente conectado", wait_until(
            lambda: client.state == "connected", 5), client.status_text())
        check("envio tx", client.send(b"Hola, puente"))
        data = b""
        end = time.time() + 5
        while time.time() < end and b"Hola, puente" not in data:
            chunk, _ = client.poll()
            data += chunk
            time.sleep(0.02)
        check("eco rx del puente", data == b"Hola, puente", repr(data))
    finally:
        client.close()

    print("3. Token incorrecto")
    bad = WebSocketLink("client", "127.0.0.1", port, "/com",
                        token="mal", reconnect=False)
    try:
        bad.start()
        check("cliente rechazado", wait_until(
            lambda: bad.state == "error", 5), bad.status_text())
    finally:
        bad.close()

    server.shutdown()
    bridge.close_serial()
    th.join(timeout=2)

    print()
    print("Resultado: %d OK, %d fallos" % (len(OK), len(FAIL)))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
