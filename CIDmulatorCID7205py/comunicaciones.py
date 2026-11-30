#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""comunicaciones.py - Transporte externo del emulador CID-7205 / SM-7213.

Esta capa conecta la linea serie historica de la terminal con el exterior.
No forma parte del nucleo: no cambia el BIOS, la ROM, el video, el teclado,
el modelo del 8251 ni los comandos documentados.  Solo transporta bytes
entre la UART del emulador y un puerto COM o un nodo WebSocket.

Transportes:
  * COM local con pyserial.
  * WebSocket cliente (la GUI se conecta a otro emulador o a un ComBridge).
  * WebSocket servidor (la GUI expone su linea para otro nodo).

Protocolo WebSocket: JSON v1 con base64.  Los mensajes de datos son:
  * ``tx``: bytes que el terminal del emisor transmitio.  El receptor los
    entrega a su propia entrada serie (RX).
  * ``rx``: bytes que el terminal del receptor debe recibir.  Es el nombre
    que usa el lado servidor/ComBridge para enviar lo que llega del host.

La direccion es relativa al cliente: el cliente envia ``tx`` y recibe
``rx``; el servidor recibe ``tx`` y envia ``rx``.  Asi el enlace cruza las
lineas TX/RX de dos terminales sin tocar el nucleo.

Uso desde la GUI:
    from comunicaciones import TransportManager
    tr = TransportManager()
    tr.connect_serial("COM3", 9600)
    tr.send(b"hola")
    data, events = tr.poll()

Tambien se puede ejecutar como modulo de prueba:
    python comunicaciones.py --list-ports
"""

from __future__ import annotations

import base64
import binascii
import json
import queue
import re
import socket
import ssl
import threading
import time
import urllib.parse
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

PROTOCOL_VERSION = 1
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8766
DEFAULT_PATH = "/com"
DEFAULT_BAUD = 9600
MAX_BAUD = 9600
BAUD_RATES = (300, 600, 1200, 2400, 4800, 9600)
MAX_FRAME = 64 * 1024
MAX_QUEUE = 256
CLIENT_NAME = "emu_gui"


class CommError(Exception):
    """Error controlado de comunicaciones."""


class CommBusy(CommError):
    """Ya hay un transporte activo."""


class CommUnavailable(CommError):
    """Falta una dependencia o el transporte no esta disponible."""


def b64encode(data: bytes) -> str:
    return base64.b64encode(bytes(data)).decode("ascii")


_B64_RE = re.compile(r"^[A-Za-z0-9+/]*={0,2}$")


def b64decode(text: Any) -> bytes:
    if not isinstance(text, str):
        raise CommError("el campo data no es texto base64")
    clean = text.strip()
    if len(clean) % 4 != 0 or not _B64_RE.match(clean):
        raise CommError("base64 no valido")
    try:
        return base64.b64decode(clean.encode("ascii"), validate=True)
    except (binascii.Error, ValueError) as exc:
        raise CommError("base64 no valido: %s" % exc)


def encode_message(kind: str, **fields: Any) -> str:
    msg = {"v": PROTOCOL_VERSION, "type": kind}
    msg.update(fields)
    return json.dumps(msg, ensure_ascii=False, separators=(",", ":"))


def decode_message(raw: Any) -> Dict[str, Any]:
    if isinstance(raw, bytes):
        try:
            raw = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise CommError("mensaje no UTF-8: %s" % exc)
    if not isinstance(raw, str):
        raise CommError("mensaje WebSocket no textual")
    try:
        msg = json.loads(raw)
    except ValueError as exc:
        raise CommError("JSON no valido: %s" % exc)
    if not isinstance(msg, dict):
        raise CommError("el mensaje no es un objeto JSON")
    if msg.get("v") != PROTOCOL_VERSION:
        raise CommError("version de protocolo no soportada: %r" % msg.get("v"))
    if not isinstance(msg.get("type"), str):
        raise CommError("falta el campo type")
    return msg


@dataclass
class CommEvent:
    """Evento de estado, error o registro para la interfaz."""

    kind: str
    message: str
    detail: str = ""
    when: float = field(default_factory=time.time)

    def line(self) -> str:
        text = self.message
        if self.detail:
            text += " (" + self.detail + ")"
        return text


class BaseLink:
    """Base de los transportes.  Acumula RX y eventos para que la GUI los lea."""

    def __init__(self) -> None:
        self._rx = bytearray()
        self._rx_lock = threading.Lock()
        self._events: "queue.Queue[CommEvent]" = queue.Queue()
        self._tx: "queue.Queue[bytes]" = queue.Queue(maxsize=MAX_QUEUE)
        self._stop = threading.Event()
        self._threads: List[threading.Thread] = []
        self.state = "closed"
        self.peer = ""
        self.last_error = ""
        self.tx_bytes = 0
        self.rx_bytes = 0
        self.started_at = 0.0

    # ------------------------------------------------------------- estado
    def _event(self, kind: str, message: str, detail: str = "") -> None:
        self._events.put(CommEvent(kind, message, detail))

    def _set_state(self, state: str, message: str, detail: str = "") -> None:
        self.state = state
        self._event("status", message, detail)

    def _fail(self, message: str, detail: str = "") -> None:
        self.last_error = message
        self.state = "error"
        self._event("error", message, detail)

    def is_open(self) -> bool:
        return self.state in ("open", "connected")

    def is_running(self) -> bool:
        if self.state in ("connecting", "listening", "open", "connected"):
            return True
        # Un cliente WebSocket puede estar en espera de reconexion: el hilo
        # sigue vivo aunque el estado sea "error".
        return any(th.is_alive() for th in self._threads)

    # ------------------------------------------------------------- datos
    def _push_rx(self, data: bytes) -> None:
        if not data:
            return
        with self._rx_lock:
            self._rx.extend(data)
        self.rx_bytes += len(data)

    def poll(self) -> Tuple[bytes, List[CommEvent]]:
        """Devuelve los bytes recibidos y los eventos pendientes."""
        with self._rx_lock:
            data = bytes(self._rx)
            self._rx.clear()
        events: List[CommEvent] = []
        while True:
            try:
                events.append(self._events.get_nowait())
            except queue.Empty:
                break
        return data, events

    def send(self, data: bytes) -> bool:
        """Encola bytes para el exterior.  False si no hay enlace o cola llena."""
        if not data or not self.is_open():
            return False
        try:
            self._tx.put_nowait(bytes(data))
            self.tx_bytes += len(data)
            return True
        except queue.Full:
            return False

    def close(self) -> None:
        self._stop.set()
        self.state = "closed"

    def join(self, timeout: float = 2.0) -> None:
        for th in list(self._threads):
            if th.is_alive() and th is not threading.current_thread():
                th.join(timeout)

    def status_text(self) -> str:
        if self.state == "connected" and self.peer:
            return "Conectado a %s" % self.peer
        if self.state == "listening" and self.peer:
            return "Escuchando en %s" % self.peer
        return {
            "closed": "Sin conexion",
            "connecting": "Conectando...",
            "listening": "Esperando cliente...",
            "open": "Puerto abierto",
            "connected": "Conectado",
            "error": "Error",
        }.get(self.state, self.state)


# ---------------------------------------------------------------------------
# COM
# ---------------------------------------------------------------------------
class SerialLink(BaseLink):
    """Puerto serie local de Windows (o ``loop://`` para pruebas)."""

    def __init__(self, port: str, baud: int = DEFAULT_BAUD,
                 bytesize: int = 8, parity: str = "N", stopbits: int = 1,
                 rtscts: bool = False) -> None:
        super().__init__()
        self.port = str(port)
        self.baud = int(baud)
        self.bytesize = int(bytesize)
        self.parity = str(parity).upper()[:1] or "N"
        self.stopbits = int(stopbits)
        self.rtscts = bool(rtscts)
        self._serial = None
        self._reader: Optional[threading.Thread] = None
        self._writer: Optional[threading.Thread] = None

    @staticmethod
    def list_ports() -> List[Tuple[str, str]]:
        """Lista de puertos COM disponibles: [(dispositivo, descripcion)]."""
        try:
            from serial.tools import list_ports as lp
        except Exception:
            return []
        out = []
        for info in lp.comports():
            desc = info.description or ""
            if info.hwid and info.hwid not in desc:
                desc = (desc + " " + info.hwid).strip()
            out.append((info.device, desc))
        return out

    def _open(self):
        try:
            import serial
        except Exception as exc:
            raise CommUnavailable(
                "falta pyserial; instale con: pip install pyserial") from exc
        kwargs = dict(baudrate=self.baud, bytesize=self.bytesize,
                      parity=self.parity, stopbits=self.stopbits,
                      timeout=0.05, write_timeout=1.0,
                      xonxoff=False, rtscts=self.rtscts, dsrdtr=False)
        if "://" in self.port:
            return serial.serial_for_url(self.port, **kwargs)
        return serial.Serial(self.port, **kwargs)

    def start(self) -> None:
        if self.is_running():
            return
        self.state = "connecting"
        try:
            self._serial = self._open()
        except Exception as exc:
            self._fail("No se pudo abrir %s" % self.port, str(exc))
            raise CommError("No se pudo abrir %s: %s" % (self.port, exc)) from exc
        self.peer = self.port
        self.started_at = time.time()
        self._set_state("open", "Puerto abierto", self.port)
        self._reader = threading.Thread(target=self._read_loop,
                                        name="com-rx", daemon=True)
        self._writer = threading.Thread(target=self._write_loop,
                                        name="com-tx", daemon=True)
        self._threads = [self._reader, self._writer]
        self._reader.start()
        self._writer.start()

    def _read_loop(self) -> None:
        ser = self._serial
        while not self._stop.is_set():
            try:
                waiting = int(getattr(ser, "in_waiting", 0) or 0)
                data = ser.read(waiting if waiting > 0 else 1)
            except Exception as exc:
                if not self._stop.is_set():
                    self._fail("Error de lectura en %s" % self.port, str(exc))
                break
            if data:
                self._push_rx(data)

    def _write_loop(self) -> None:
        ser = self._serial
        while not self._stop.is_set():
            try:
                chunk = self._tx.get(timeout=0.1)
            except queue.Empty:
                continue
            try:
                ser.write(chunk)
                ser.flush()
            except Exception as exc:
                if not self._stop.is_set():
                    self._fail("Error de escritura en %s" % self.port, str(exc))
                break

    def close(self) -> None:
        if self._stop.is_set():
            return
        self._stop.set()
        try:
            if self._serial is not None:
                self._serial.close()
        except Exception:
            pass
        self._serial = None
        self.state = "closed"
        self._event("status", "Puerto cerrado", self.port)
        self.join(1.5)


# ---------------------------------------------------------------------------
# WebSocket
# ---------------------------------------------------------------------------
def _ssl_context(certfile: Optional[str] = None,
                 keyfile: Optional[str] = None,
                 verify: bool = True) -> ssl.SSLContext:
    if certfile:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ctx.load_cert_chain(certfile, keyfile or None)
        return ctx
    if verify:
        return ssl.create_default_context()
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def parse_ws_uri(uri: str) -> Tuple[str, int, str, bool]:
    """Devuelve (host, puerto, ruta, tls) de ws:// o wss://."""
    text = str(uri or "").strip()
    if not text:
        text = "ws://%s:%d%s" % (DEFAULT_HOST, DEFAULT_PORT, DEFAULT_PATH)
    if "://" not in text:
        text = "ws://" + text
    parts = urllib.parse.urlsplit(text)
    if parts.scheme not in ("ws", "wss"):
        raise CommError("el esquema debe ser ws:// o wss://")
    host = parts.hostname or DEFAULT_HOST
    port = int(parts.port or (443 if parts.scheme == "wss" else 80))
    path = parts.path or DEFAULT_PATH
    if parts.query:
        path += "?" + parts.query
    return host, port, path, parts.scheme == "wss"


def build_ws_uri(host: str, port: int, path: str = DEFAULT_PATH,
                 tls: bool = False) -> str:
    scheme = "wss" if tls else "ws"
    host = str(host or DEFAULT_HOST).strip()
    if "://" in host:
        return host
    if ":" in host and not host.startswith("["):
        host = "[" + host + "]"
    p = str(path or DEFAULT_PATH)
    if not p.startswith("/"):
        p = "/" + p
    return "%s://%s:%d%s" % (scheme, host, int(port), p)


class WebSocketLink(BaseLink):
    """Enlace WebSocket con protocolo JSON v1.

    ``role='client'`` se conecta a otro nodo; ``role='server'`` expone la
    linea local y acepta un solo cliente.
    """

    def __init__(self, role: str = "client", host: str = DEFAULT_HOST,
                 port: int = DEFAULT_PORT, path: str = DEFAULT_PATH,
                 token: str = "", tls: bool = False,
                 certfile: Optional[str] = None,
                 keyfile: Optional[str] = None,
                 verify_tls: bool = True, reconnect: bool = True,
                 client_name: str = CLIENT_NAME) -> None:
        super().__init__()
        if role not in ("client", "server"):
            raise CommError("role debe ser client o server")
        self.role = role
        self.host = str(host or DEFAULT_HOST)
        self.port = int(port)
        self.path = str(path or DEFAULT_PATH)
        if not self.path.startswith("/"):
            self.path = "/" + self.path
        self.token = str(token or "")
        self.tls = bool(tls)
        self.certfile = certfile
        self.keyfile = keyfile
        self.verify_tls = bool(verify_tls)
        self.reconnect = bool(reconnect)
        self.client_name = str(client_name or CLIENT_NAME)
        self._server = None
        self._active = None
        self._active_lock = threading.Lock()
        self._send_lock = threading.Lock()
        self._thread: Optional[threading.Thread] = None

    # ------------------------------------------------------------- arranque
    def start(self) -> None:
        if self.is_running():
            return
        self.started_at = time.time()
        if self.role == "client":
            self.state = "connecting"
            self.peer = build_ws_uri(self.host, self.port, self.path, self.tls)
            self._set_state("connecting", "Conectando...", self.peer)
            self._thread = threading.Thread(target=self._client_loop,
                                            name="ws-client", daemon=True)
        else:
            self.state = "listening"
            self.peer = "%s:%d%s" % (self.host, self.port, self.path)
            self._set_state("listening", "Esperando cliente...", self.peer)
            self._thread = threading.Thread(target=self._server_loop,
                                            name="ws-server", daemon=True)
        self._threads = [self._thread]
        self._thread.start()

    def _client_loop(self) -> None:
        try:
            from websockets.sync.client import connect
            from websockets.exceptions import ConnectionClosed
        except Exception as exc:
            self._fail("falta websockets", str(exc))
            return

        uri = build_ws_uri(self.host, self.port, self.path, self.tls)
        backoff = 1.0
        while not self._stop.is_set():
            ws = None
            try:
                ssl_ctx = _ssl_context(verify=self.verify_tls) if self.tls else None
                ws = connect(uri, ssl=ssl_ctx, open_timeout=5,
                             close_timeout=2, max_size=MAX_FRAME,
                             ping_interval=None, ping_timeout=None)
                self._send_json(ws, "hello", token=self.token,
                                client=self.client_name)
                raw = ws.recv(timeout=5)
                hello = decode_message(raw)
                if hello.get("type") == "error":
                    raise CommError(str(hello.get("message") or "rechazado"))
                if hello.get("type") != "hello" or not hello.get("ok", False):
                    raise CommError("respuesta hello no valida")
                self.peer = str(hello.get("node") or uri)
                self._set_state("connected", "Conectado", self.peer)
                backoff = 1.0
                self._pump(ws, "client", ConnectionClosed)
            except Exception as exc:
                if self._stop.is_set():
                    break
                self._fail("WebSocket: %s" % exc, uri)
            finally:
                try:
                    if ws is not None:
                        ws.close()
                except Exception:
                    pass
                self.state = "closed" if self._stop.is_set() else "error"
            if not self.reconnect or self._stop.is_set():
                break
            self._event("status", "Reintentando en %.0f s" % backoff, uri)
            if self._stop.wait(backoff):
                break
            backoff = min(5.0, backoff * 2.0)

    def _server_loop(self) -> None:
        try:
            from websockets.sync.server import serve
        except Exception as exc:
            self._fail("falta websockets", str(exc))
            return
        ssl_ctx = _ssl_context(self.certfile, self.keyfile) if self.tls else None
        try:
            self._server = serve(
                self._handle_server, self.host, self.port,
                ssl=ssl_ctx, max_size=MAX_FRAME,
                ping_interval=None, ping_timeout=None,
                process_request=self._process_request)
        except Exception as exc:
            self._fail("No se pudo escuchar en %s:%d" % (self.host, self.port),
                       str(exc))
            return
        try:
            self._server.serve_forever()
        except Exception as exc:
            if not self._stop.is_set():
                self._fail("Servidor WebSocket detenido", str(exc))
        finally:
            self.state = "closed" if self._stop.is_set() else "error"
            self._event("status", "Servidor detenido", self.peer)

    def _process_request(self, connection, request):
        # Solo se acepta la ruta configurada; el resto es HTTP 404.
        if request.path == self.path:
            return None
        try:
            from websockets.http11 import Response
            from websockets.datastructures import Headers
            body = b"No encontrado. El WebSocket vive en " + self.path.encode("ascii") + b"\n"
            return Response(404, "Not Found",
                            Headers({"Content-Type": "text/plain; charset=utf-8",
                                     "Content-Length": str(len(body))}), body)
        except Exception:
            return None

    def _handle_server(self, ws) -> None:
        with self._active_lock:
            if self._active is not None:
                try:
                    self._send_json(ws, "error", code="BUSY",
                                    message="Ya hay un cliente conectado")
                except Exception:
                    pass
                try:
                    ws.close()
                except Exception:
                    pass
                return
            self._active = ws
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
                self._send_json(ws, "error", code="AUTH",
                                message="Token incorrecto")
                raise CommError("token incorrecto")
            self._send_json(ws, "hello", ok=True, node="emu_gui",
                            version="1.0", role="server")
            self.peer = peer
            self._set_state("connected", "Cliente conectado", peer)
            self._pump(ws, "server", None)
        except Exception as exc:
            if not self._stop.is_set():
                self._fail("Cliente WebSocket: %s" % exc, peer)
        finally:
            with self._active_lock:
                self._active = None
            try:
                ws.close()
            except Exception:
                pass
            if not self._stop.is_set():
                self.state = "listening"
                self._set_state("listening", "Esperando cliente...", self.peer)

    # ------------------------------------------------------------- bombeo
    def _send_json(self, ws, kind: str, **fields: Any) -> None:
        text = encode_message(kind, **fields)
        with self._send_lock:
            ws.send(text)

    def _pump(self, ws, side: str, connection_closed) -> None:
        while not self._stop.is_set():
            # Vaciar la cola de salida.
            while True:
                try:
                    chunk = self._tx.get_nowait()
                except queue.Empty:
                    break
                if not chunk:
                    continue
                kind = "tx" if side == "client" else "rx"
                self._send_json(ws, kind, data=b64encode(chunk))
            # Leer un mensaje, con espera corta para atender el cierre.
            try:
                raw = ws.recv(timeout=0.05)
            except TimeoutError:
                continue
            except Exception as exc:
                if connection_closed is not None and isinstance(exc, connection_closed):
                    break
                if self._stop.is_set():
                    break
                raise
            self._handle_message(ws, side, raw)

    def _handle_message(self, ws, side: str, raw: Any) -> None:
        msg = decode_message(raw)
        kind = msg["type"]
        if kind == "ping":
            self._send_json(ws, "pong", id=msg.get("id"))
            return
        if kind == "pong":
            return
        if kind in ("tx", "rx"):
            data = b64decode(msg.get("data"))
            if len(data) > MAX_FRAME:
                raise CommError("trama de datos demasiado grande")
            # El cliente recibe rx; el servidor recibe tx.  El otro nombre
            # se acepta como compatibilidad, pero no se usa en el enlace
            # normal para no crear realimentacion.
            expected = "rx" if side == "client" else "tx"
            if kind == expected:
                self._push_rx(data)
            return
        if kind == "hello":
            return
        if kind == "status":
            self._event("status", "Estado del nodo",
                        str(msg.get("state") or msg.get("message") or ""))
            return
        if kind == "error":
            self._event("error", str(msg.get("message") or "error del nodo"),
                        str(msg.get("code") or ""))
            return
        if kind == "log":
            self._event("log", str(msg.get("message") or "registro"),
                        str(msg.get("direction") or ""))
            return
        if kind == "pause":
            self._event("log", "Pausa remota",
                        "pausado" if msg.get("paused") else "reanudado")
            return
        if kind == "close":
            raise CommError("el nodo cerro la conexion")
        # Tipo desconocido: se ignora para permitir extensiones.

    # ------------------------------------------------------------- cierre
    def close(self) -> None:
        if self._stop.is_set():
            return
        self._stop.set()
        try:
            if self._server is not None:
                self._server.shutdown()
        except Exception:
            pass
        with self._active_lock:
            ws = self._active
        if ws is not None:
            try:
                ws.close()
            except Exception:
                pass
        self.state = "closed"
        self._event("status", "Desconectado", self.peer)
        self.join(2.0)


# ---------------------------------------------------------------------------
# Gestor de un solo transporte
# ---------------------------------------------------------------------------
class TransportManager:
    """Mantiene un unico transporte activo y lo presenta a la GUI."""

    def __init__(self) -> None:
        self.link: Optional[BaseLink] = None
        self.kind = ""
        self._lock = threading.Lock()

    def _check_free(self) -> None:
        if self.link is not None and self.link.is_running():
            raise CommBusy("ya hay un transporte activo; desconecte primero")

    def _install(self, link: BaseLink, kind: str) -> BaseLink:
        with self._lock:
            self._check_free()
            self.link = link
            self.kind = kind
        try:
            link.start()
        except Exception:
            with self._lock:
                if self.link is link:
                    self.link = None
                    self.kind = ""
            link.close()
            raise
        return link

    def connect_serial(self, port: str, baud: int = DEFAULT_BAUD,
                       bytesize: int = 8, parity: str = "N",
                       stopbits: int = 1) -> SerialLink:
        if not port:
            raise CommError("indique un puerto COM")
        if not (300 <= int(baud) <= MAX_BAUD):
            raise CommError("la velocidad debe estar entre 300 y 9600")
        link = SerialLink(port, baud, bytesize, parity, stopbits)
        return self._install(link, "COM")  # type: ignore[return-value]

    def connect_ws_client(self, host: str, port: int = DEFAULT_PORT,
                          path: str = DEFAULT_PATH, token: str = "",
                          tls: bool = False, verify_tls: bool = True,
                          reconnect: bool = True) -> WebSocketLink:
        link = WebSocketLink("client", host, port, path, token, tls,
                             verify_tls=verify_tls, reconnect=reconnect)
        return self._install(link, "WebSocket cliente")  # type: ignore[return-value]

    def connect_ws_server(self, host: str = DEFAULT_HOST,
                          port: int = DEFAULT_PORT,
                          path: str = DEFAULT_PATH, token: str = "",
                          tls: bool = False, certfile: Optional[str] = None,
                          keyfile: Optional[str] = None) -> WebSocketLink:
        link = WebSocketLink("server", host, port, path, token, tls,
                             certfile=certfile, keyfile=keyfile)
        return self._install(link, "WebSocket servidor")  # type: ignore[return-value]

    def disconnect(self) -> None:
        with self._lock:
            link = self.link
            self.link = None
            self.kind = ""
        if link is not None:
            link.close()

    def send(self, data: bytes) -> bool:
        link = self.link
        if link is None:
            return False
        return link.send(data)

    def poll(self) -> Tuple[bytes, List[CommEvent]]:
        link = self.link
        if link is None:
            return b"", []
        return link.poll()

    def is_open(self) -> bool:
        return bool(self.link and self.link.is_open())

    def is_running(self) -> bool:
        return bool(self.link and self.link.is_running())

    def status_text(self) -> str:
        if self.link is None:
            return "Sin conexion"
        return self.link.status_text()

    def counters(self) -> Tuple[int, int]:
        if self.link is None:
            return 0, 0
        return self.link.tx_bytes, self.link.rx_bytes


# ---------------------------------------------------------------------------
# Prueba de linea de comandos
# ---------------------------------------------------------------------------
def _main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description="Transporte del emulador CM7213")
    ap.add_argument("--list-ports", action="store_true",
                    help="lista los puertos COM disponibles")
    ap.add_argument("--com", help="abre un puerto COM y hace eco")
    ap.add_argument("--baud", type=int, default=DEFAULT_BAUD)
    ap.add_argument("--ws", help="conecta a un WebSocket y hace eco")
    ap.add_argument("--token", default="")
    args = ap.parse_args()
    if args.list_ports:
        ports = SerialLink.list_ports()
        if not ports:
            print("No se encontraron puertos COM.")
        for dev, desc in ports:
            print("%-10s %s" % (dev, desc))
        return 0
    if args.com:
        link = SerialLink(args.com, args.baud)
    elif args.ws:
        host, port, path, tls = parse_ws_uri(args.ws)
        link = WebSocketLink("client", host, port, path, args.token, tls)
    else:
        ap.print_help()
        return 2
    link.start()
    print(link.status_text())
    try:
        while True:
            data, events = link.poll()
            for ev in events:
                print("[%s] %s" % (ev.kind, ev.line()))
            if data:
                print("RX:", data.hex(" "))
                link.send(data)
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        link.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
