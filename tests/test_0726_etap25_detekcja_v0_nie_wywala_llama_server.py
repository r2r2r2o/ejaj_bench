"""test_0726_etap25_detekcja_v0_nie_wywala_llama_server — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import http
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from localbench.client import LLMClient
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_etap25_detekcja_v0_nie_wywala_llama_server(monkeypatch):
    """Serwer bez /api/v0 (czysty llama.cpp) musi działać po staremu."""
    import json as _json
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    from localbench.client import LLMClient

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            body = _json.dumps({"error": "Unexpected endpoint"}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        c = LLMClient(f"http://127.0.0.1:{srv.server_address[1]}")
        assert c.lmstudio_v0() is False
    finally:
        srv.shutdown()

