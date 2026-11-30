#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la capa de comunicaciones (sin Tkinter).

Uso:
    python probar_comunicaciones.py

Cubre:
  * base64 y protocolo JSON v1;
  * analisis de URI ws:// y wss://;
  * puerto serie virtual loop:// con pyserial;
  * WebSocket cliente/servidor en localhost;
  * exclusividad de TransportManager.

No modifica el nucleo ni necesita hardware.
"""
from __future__ import annotations

import socket
import sys
import time

from comunicaciones import (
    BAUD_RATES, CommBusy, SerialLink, TransportManager, WebSocketLink,
    b64decode, b64encode, build_ws_uri, decode_message, encode_message,
    parse_ws_uri,
)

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


def drain(link, timeout=5.0):
    end = time.time() + timeout
    out = bytearray()
    events = []
    while time.time() < end:
        data, evs = link.poll()
        out.extend(data)
        events.extend(evs)
        if out:
            break
        time.sleep(0.02)
    return bytes(out), events


def main():
    print("1. Base64 y protocolo")
    raw = bytes(range(256))
    check("base64 ida y vuelta", b64decode(b64encode(raw)) == raw)
    msg = decode_message(encode_message("tx", data=b64encode(b"ABC")))
    check("mensaje tx con version", msg["v"] == 1 and msg["type"] == "tx")
    check("datos base64", b64decode(msg["data"]) == b"ABC")
    try:
        b64decode("!")
        check("base64 invalido rechazado", False)
    except Exception:
        check("base64 invalido rechazado", True)

    print("2. URI WebSocket")
    host, port, path, tls = parse_ws_uri("ws://192.168.1.50:8766/com")
    check("host ws", host == "192.168.1.50", host)
    check("puerto ws", port == 8766, str(port))
    check("ruta ws", path == "/com", path)
    check("sin TLS", tls is False)
    host, port, path, tls = parse_ws_uri("wss://example.test:443/linea")
    check("TLS detectado", tls is True and port == 443)
    check("URI construida", build_ws_uri("127.0.0.1", 8766, "/com") ==
          "ws://127.0.0.1:8766/com")

    print("3. Puertos y velocidades")
    check("9600 es el maximo", max(BAUD_RATES) == 9600)
    check("incluye 300", 300 in BAUD_RATES)
    check("lista de puertos no falla", isinstance(SerialLink.list_ports(), list))

    print("4. COM virtual loop://")
    link = SerialLink("loop://", 9600)
    try:
        link.start()
        check("loop:// abierto", link.is_open(), link.status_text())
        check("envio aceptado", link.send(b"Hola, COM"))
        data, _ = drain(link)
        check("eco loop:// recibido", data == b"Hola, COM", repr(data))
        check("contador TX", link.tx_bytes == len(b"Hola, COM"),
              str(link.tx_bytes))
        check("contador RX", link.rx_bytes == len(b"Hola, COM"),
              str(link.rx_bytes))
    finally:
        link.close()
    check("loop:// cerrado", link.state == "closed", link.state)

    print("5. WebSocket cliente y servidor")
    port = free_port()
    server = WebSocketLink("server", "127.0.0.1", port, "/com", token="clave")
    client = WebSocketLink("client", "127.0.0.1", port, "/com", token="clave",
                           reconnect=False)
    try:
        server.start()
        check("servidor escuchando", wait_until(
            lambda: server.state == "listening", 3), server.status_text())
        client.start()
        check("cliente conectado", wait_until(
            lambda: client.state == "connected", 5), client.status_text())
        check("servidor ve cliente", wait_until(
            lambda: server.state == "connected", 5), server.status_text())

        check("cliente envia tx", client.send(b"desde cliente"))
        data, _ = drain(server)
        check("servidor recibe tx", data == b"desde cliente", repr(data))

        check("servidor envia rx", server.send(b"desde servidor"))
        data, _ = drain(client)
        check("cliente recibe rx", data == b"desde servidor", repr(data))
    finally:
        client.close()
        server.close()
    check("cliente cerrado", client.state == "closed", client.state)
    check("servidor cerrado", server.state == "closed", server.state)

    print("6. Token incorrecto")
    port = free_port()
    server = WebSocketLink("server", "127.0.0.1", port, "/com", token="clave")
    client = WebSocketLink("client", "127.0.0.1", port, "/com", token="mal",
                           reconnect=False)
    try:
        server.start()
        wait_until(lambda: server.state == "listening", 3)
        client.start()
        check("cliente rechazado", wait_until(
            lambda: client.state == "error", 5), client.status_text())
        check("servidor sigue esperando", wait_until(
            lambda: server.state == "listening", 5), server.status_text())
    finally:
        client.close()
        server.close()

    print("7. Exclusividad")
    mgr = TransportManager()
    first = mgr.connect_serial("loop://", 9600)
    try:
        try:
            mgr.connect_serial("loop://", 9600)
            check("segundo transporte rechazado", False)
        except CommBusy:
            check("segundo transporte rechazado", True)
        check("gestor abierto", mgr.is_open())
    finally:
        mgr.disconnect()
    check("gestor cerrado", not mgr.is_running(), mgr.status_text())
    check("primer enlace cerrado", first.state == "closed", first.state)

    print()
    print("Resultado: %d OK, %d fallos" % (len(OK), len(FAIL)))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
