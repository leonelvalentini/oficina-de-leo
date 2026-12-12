#!/usr/bin/env python3
"""Alarma de mentira: responde como una real, pero no está conectada a nada.

Arrancar:  python3 simulador.py
Probar:    python3 simulador.py estado | armar | desarmar   (en otra terminal)
Dirección: http://127.0.0.1:8099  (GET /estado, POST /armar, POST /desarmar)
Toda orden que llega, incluso una que no existe, se anota en ordenes.log.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

PUERTO = 8099
ORDENES = {"/armar": "armada", "/desarmar": "desarmada"}
estado = {"estado": "desarmada"}


class Alarma(BaseHTTPRequestHandler):
    def atender(self):
        largo = int(self.headers.get("Content-Length", 0))
        datos = self.rfile.read(largo).decode(errors="replace")
        codigo, respuesta = 200, estado
        if self.command == "POST" and self.path in ORDENES:
            estado["estado"] = ORDENES[self.path]
        elif not (self.command == "GET" and self.path == "/estado"):
            codigo, respuesta = 404, {"error": "orden desconocida"}
        if self.command != "GET" or codigo == 404:
            nota = "SIMULADO" if codigo == 200 else "DESCONOCIDA"
            linea = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC  {nota}  {self.command} {self.path} {datos}".rstrip()
            print(linea, flush=True)
            with open("ordenes.log", "a", encoding="utf-8") as registro:
                registro.write(linea + "\n")
        cuerpo = json.dumps(respuesta).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = atender

    def log_message(self, *args):
        pass


if len(sys.argv) > 1:
    orden = sys.argv[1]
    pedido = urllib.request.Request(f"http://127.0.0.1:{PUERTO}/{orden}", method="GET" if orden == "estado" else "POST")
    print(urllib.request.urlopen(pedido).read().decode())
else:
    print(f"Alarma de mentira en http://127.0.0.1:{PUERTO} (Ctrl+C para salir)", flush=True)
    HTTPServer(("127.0.0.1", PUERTO), Alarma).serve_forever()
