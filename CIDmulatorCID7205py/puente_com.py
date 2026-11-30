#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""puente_com.py - ComBridge entre un puerto COM y WebSocket.

Abre un puerto serie de Windows y lo publica con el protocolo JSON v1 de
``comunicaciones.py``.  La web (`_5`) o la GUI Python pueden conectarse como
clientes.  Tambien puede servir el HTML del emulador en el mismo puerto para
que Web Serial tenga un contexto seguro (``http://127.0.0.1``).

Uso:
    python puente_com.py --list-ports
    python puente_com.py --port COM3 --baud 9600
    python puente_com.py --port COM3 --serve --open
    python puente_com.py --port COM3 --host 0.0.0.0 --token secreto

El puente no modifica el nucleo ni el HTML: solo transporta bytes.  Un solo
cliente por puerto serie.
"""

from __future__ import annotations

import argparse
import os
import ssl
import sys
import threading
import time
import webbrowser
from pathlib import Path
from typing import Optional

from comunicaciones import (
    DEFAULT_BAUD, DEFAULT_HOST, DEFAULT_PATH, DEFAULT_PORT, MAX_BAUD,
    MAX_FRAME, CommError, SerialLink, b64decode, b64encode, decode_message,
    encode_message,
)

HERE = Path(__file__).resolve().parent
WEB = HERE.parent / "webemu_cm7213"
HTML_CANDIDATES = (
    WEB / "CIDmulatorCID7205_5.html",
    WEB / "CM7213.html",
    WEB / "CIDmulatorCID7205_4.html",
)


def log(message: str) -> None:
    print("[%s] %s" % (time.strftime("%H:%M:%S"), message), flush=True)


class Bridge:
    def __init__(self, port: Optional[str] = None, baud: int = DEFAULT_BAUD,
                 path: str = DEFAULT_PATH, token: str = "",
                 serve_html: bool = False) -> None:
        self.default_port = port
        self.default_baud = int(baud)
        self.path = path if path.startswith("/") else "/" + path
        self.token = token
        self.serve_html = serve_html
        self.serial: Optional[SerialLink] = None
        self.serial_lock = threading.Lock()
        self.active = None
        self.active_lock = threading.Lock()
        self.send_lock = threading.Lock()
        self.stop = threading.Event()
        self.html = self._load_html()
        self.html_name = self.html[0] if self.html else ""

    # ------------------------------------------------------------- HTML
    def _load_html(self):
        if not self.serve_html:
            return None
        for path in HTML_CANDIDATES:
            if path.is_file():
                try:
                    data = path.read_bytes()
                except OSError as exc:
                    log("No se pudo leer %s: %s" % (path, exc))
                    continue
                log("HTML servido: %s (%d bytes)" % (path.name, len(data)))
                return path.name, data
        log("Aviso: no se encontro el HTML; --serve respondera 404.")
        return None

    # ------------------------------------------------------------- serie
    def open_serial(self, port: str, baud: int) -> None:
        if not port:
            raise CommError("indique un puerto COM")
        if not (300 <= int(baud) <= MAX_BAUD):
            raise CommError("la velocidad debe estar entre 300 y 9600")
        with self.serial_lock:
            if self.serial is not None:
                try:
                    self.serial.close()
                except Exception:
                    pass
                self.serial = None
            link = SerialLink(port, baud)
            link.start()
            self.serial = link
        log("COM abierto: %s a %d baudios" % (port, baud))

    def close_serial(self) -> None:
        with self.serial_lock:
            link = self.serial
            self.serial = None
        if link is not None:
            try:
                link.close()
            except Exception:
                pass
            log("COM cerrado")

    def serial_state(self):
        link = self.serial
        if link is None:
            return None
        return link

    # ------------------------------------------------------------- envio
    def send_json(self, ws, kind: str, **fields) -> None:
        text = encode_message(kind, **fields)
        with self.send_lock:
            ws.send(text)

    def send_status(self, ws, state: str, **extra) -> None:
        link = self.serial_state()
        fields = {"state": state}
        if link is not None:
            fields["port"] = link.port
            fields["baud"] = link.baud
        fields.update(extra)
        self.send_json(ws, "status", **fields)

    def send_error(self, ws, code: str, message: str) -> None:
        self.send_json(ws, "error", code=code, message=message)

    # ------------------------------------------------------------- cliente
    def handle(self, ws) -> None:
        with self.active_lock:
            if self.active is not None:
                try:
                    self.send_error(ws, "BUSY", "Ya hay un cliente conectado")
                except Exception:
                    pass
                try:
                    ws.close()
                except Exception:
                    pass
                return
            self.active = ws
        peer = ""
        try:
            try:
                peer = "%s:%s" % ws.remote_address[:2]
            except Exception:
                peer = "cliente"
            raw = ws.recv(timeout=5)
            hello = decode_message(raw)
            if hello.get("type") != "hello":
                raise CommError("se esperaba hello")
            if self.token and str(hello.get("token") or "") != self.token:
                self.send_error(ws, "AUTH", "Token incorrecto")
                raise CommError("token incorrecto")
            self.send_json(ws, "hello", ok=True, node="ComBridge",
                           version="1.0", role="server",
                           ports=[d for d, _ in SerialLink.list_ports()])
            log("Cliente conectado: %s" % peer)
            if self.default_port:
                try:
                    link = self.serial_state()
                    if link is None or not link.is_open():
                        self.open_serial(self.default_port, self.default_baud)
                    self.send_status(ws, "open")
                except Exception as exc:
                    self.send_error(ws, "PORT", str(exc))
            else:
                self.send_status(ws, "waiting")
            self._loop(ws)
        except Exception as exc:
            if not self.stop.is_set():
                log("Cliente desconectado: %s (%s)" % (peer, exc))
        finally:
            with self.active_lock:
                self.active = None
            self.close_serial()
            try:
                ws.close()
            except Exception:
                pass
            log("Esperando cliente...")

    def _loop(self, ws) -> None:
        while not self.stop.is_set():
            # Serie -> WebSocket.
            link = self.serial_state()
            if link is not None:
                data, events = link.poll()
                for ev in events:
                    if ev.kind == "error":
                        self.send_error(ws, "SERIAL", ev.line())
                    else:
                        self.send_json(ws, "log", direction="serial",
                                       message=ev.line())
                if data:
                    self.send_json(ws, "rx", data=b64encode(data))
            # WebSocket -> serie.
            try:
                raw = ws.recv(timeout=0.05)
            except TimeoutError:
                continue
            msg = decode_message(raw)
            kind = msg["type"]
            if kind == "ping":
                self.send_json(ws, "pong", id=msg.get("id"))
            elif kind == "tx":
                data = b64decode(msg.get("data"))
                if len(data) > MAX_FRAME:
                    self.send_error(ws, "SIZE", "trama demasiado grande")
                    continue
                link = self.serial_state()
                if link is None or not link.is_open():
                    self.send_error(ws, "CLOSED", "el COM no esta abierto")
                elif not link.send(data):
                    self.send_error(ws, "QUEUE", "cola de salida llena")
            elif kind == "open":
                port = str(msg.get("port") or self.default_port or "")
                try:
                    baud = int(msg.get("baud") or self.default_baud)
                    self.open_serial(port, baud)
                    self.send_status(ws, "open")
                except Exception as exc:
                    self.send_error(ws, "PORT", str(exc))
            elif kind == "close":
                self.close_serial()
                self.send_status(ws, "waiting")
            elif kind == "pause":
                self.send_json(ws, "log", direction="flow",
                               message="pausa remota: %s" % bool(msg.get("paused")))
            elif kind in ("rx", "hello", "status", "error", "log", "pong"):
                pass
            else:
                self.send_error(ws, "TYPE", "tipo desconocido: %s" % kind)

    # ------------------------------------------------------------- HTTP
    def process_request(self, connection, request):
        path = request.path.split("?", 1)[0]
        if path == self.path:
            return None
        from websockets.datastructures import Headers
        from websockets.http11 import Response
        if self.html and path in ("/", "/index.html", "/" + self.html_name):
            name, body = self.html
            headers = Headers({
                "Content-Type": "text/html; charset=utf-8",
                "Content-Length": str(len(body)),
                "Cache-Control": "no-store",
            })
            return Response(200, "OK", headers, body)
        body = ("No encontrado. Abra / para el emulador o use el WebSocket "
                "en %s\n" % self.path).encode("utf-8")
        return Response(404, "Not Found", Headers({
            "Content-Type": "text/plain; charset=utf-8",
            "Content-Length": str(len(body)),
        }), body)


def _ssl_server(cert: str, key: str) -> ssl.SSLContext:
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(cert, key or None)
    return ctx


def main() -> int:
    ap = argparse.ArgumentParser(
        description="ComBridge COM <-> WebSocket para el emulador CID-7205")
    ap.add_argument("--port", help="puerto COM (por ejemplo COM3)")
    ap.add_argument("--baud", type=int, default=DEFAULT_BAUD,
                    help="velocidad (300-9600)")
    ap.add_argument("--host", default=DEFAULT_HOST,
                    help="interfaz de escucha (127.0.0.1 por defecto)")
    ap.add_argument("--ws-port", type=int, default=DEFAULT_PORT,
                    help="puerto WebSocket/HTTP (8766 por defecto)")
    ap.add_argument("--path", default=DEFAULT_PATH,
                    help="ruta del WebSocket (/com por defecto)")
    ap.add_argument("--token", default="", help="token de acceso (opcional)")
    ap.add_argument("--serve", action="store_true",
                    help="sirve el HTML del emulador en el mismo puerto")
    ap.add_argument("--open", action="store_true",
                    help="abre el navegador si se usa --serve")
    ap.add_argument("--tls-cert", default="", help="certificado TLS")
    ap.add_argument("--tls-key", default="", help="clave TLS")
    ap.add_argument("--list-ports", action="store_true",
                    help="lista los puertos COM y termina")
    args = ap.parse_args()

    if args.list_ports:
        ports = SerialLink.list_ports()
        if not ports:
            print("No se encontraron puertos COM.")
        for dev, desc in ports:
            print("%-10s %s" % (dev, desc))
        return 0

    if args.tls_cert and not args.tls_key:
        ap.error("--tls-cert requiere --tls-key")
    if args.tls_key and not args.tls_cert:
        ap.error("--tls-key requiere --tls-cert")
    if not (300 <= args.baud <= 9600):
        ap.error("--baud debe estar entre 300 y 9600")

    bridge = Bridge(args.port, args.baud, args.path, args.token, args.serve)
    if args.port:
        try:
            bridge.open_serial(args.port, args.baud)
        except Exception as exc:
            log("No se pudo abrir %s: %s" % (args.port, exc))
            return 1

    try:
        from websockets.sync.server import serve
    except Exception as exc:
        log("Falta websockets; instale con: pip install websockets")
        log(str(exc))
        bridge.close_serial()
        return 1

    ssl_ctx = None
    if args.tls_cert:
        try:
            ssl_ctx = _ssl_server(args.tls_cert, args.tls_key)
        except Exception as exc:
            log("No se pudo cargar TLS: %s" % exc)
            bridge.close_serial()
            return 1

    try:
        server = serve(bridge.handle, args.host, args.ws_port,
                       ssl=ssl_ctx, max_size=MAX_FRAME,
                       ping_interval=20, ping_timeout=20,
                       process_request=bridge.process_request)
    except Exception as exc:
        log("No se pudo escuchar en %s:%d: %s" % (args.host, args.ws_port, exc))
        bridge.close_serial()
        return 1

    scheme = "wss" if ssl_ctx else "ws"
    http_scheme = "https" if ssl_ctx else "http"
    log("WebSocket: %s://%s:%d%s" % (scheme, args.host, args.ws_port, args.path))
    if args.serve:
        log("HTML: %s://%s:%d/" % (http_scheme, args.host, args.ws_port))
    log("Un solo cliente. Ctrl+C para terminar.")

    if args.open and args.serve:
        host = "127.0.0.1" if args.host in ("0.0.0.0", "::") else args.host
        threading.Timer(
            0.6, lambda: webbrowser.open(
                "%s://%s:%d/" % (http_scheme, host, args.ws_port))).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log("Interrumpido por el usuario")
    finally:
        bridge.stop.set()
        try:
            server.shutdown()
        except Exception:
            pass
        bridge.close_serial()
    return 0


if __name__ == "__main__":
    sys.exit(main())
