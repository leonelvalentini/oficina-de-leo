#!/usr/bin/env python3
"""Fake alarm: it answers like a real one, but it isn't connected to anything.

Start:    python3 simulator.py
Try it:   python3 simulator.py status | arm | disarm   (in another terminal)
Address:  http://127.0.0.1:8099  (GET /status, POST /arm, POST /disarm)
Every order that arrives, even one that doesn't exist, is written to orders.log.
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8099
ORDERS = {"/arm": "armed", "/disarm": "disarmed"}
state = {"status": "disarmed"}


class Alarm(BaseHTTPRequestHandler):
    def respond(self):
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode(errors="replace")
        code, reply = 200, state
        if self.command == "POST" and self.path in ORDERS:
            state["status"] = ORDERS[self.path]
        elif not (self.command == "GET" and self.path == "/status"):
            code, reply = 404, {"error": "unknown order"}
        if self.command != "GET" or code == 404:
            note = "SIMULATED" if code == 200 else "UNKNOWN"
            line = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC  {note}  {self.command} {self.path} {data}".rstrip()
            print(line, flush=True)
            with open("orders.log", "a", encoding="utf-8") as log:
                log.write(line + "\n")
        body = json.dumps(reply).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = respond

    def log_message(self, *args):
        pass


if len(sys.argv) > 1:
    order = sys.argv[1]
    request = urllib.request.Request(f"http://127.0.0.1:{PORT}/{order}", method="GET" if order == "status" else "POST")
    print(urllib.request.urlopen(request).read().decode())
else:
    print(f"Fake alarm at http://127.0.0.1:{PORT} (Ctrl+C to quit)", flush=True)
    HTTPServer(("127.0.0.1", PORT), Alarm).serve_forever()
