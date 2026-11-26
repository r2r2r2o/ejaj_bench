"""test_0894_urwany_stream_to_blad_infrastruktury_nie_odpowiedz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import http
from http.server import BaseHTTPRequestHandler
from localbench.client import LLMClient, LLMError
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_urwany_stream_to_blad_infrastruktury_nie_odpowiedz():
    """Wada #46: strumień urwany bez `[DONE]` i `finish_reason` wracał jako odpowiedź.

    Zmierzone na serwerze, który wysyła 3 fragmenty i zamyka połączenie:

        text='To jest urwane'   finish_reason=None   usage={'completion_tokens': 3,
                                                          'estimated': True}

    Nic nie sygnalizowało błędu, więc rekord wchodził do MIANOWNIKA jako
    „model odpowiedział i nie trafił” (`answered_tasks=1, model_errors=0`).
    Model tracił punkty za odpowiedź, której serwer nie dokończył — czyli wynik
    zależał od infrastruktury, nie od modelu.

    Poprawnymi sygnałami końca są: `finish_reason`, `[DONE]`, `usage` albo
    `timings`. Brak wszystkich czterech = przerwany strumień.
    """
    import json
    import sys
    import os
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.client import LLMClient, LLMError

    def _serwer(tryb: str):
        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):  # noqa: D401
                pass

            def do_GET(self):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b'{"status":"ok"}')

            def do_POST(self):
                n = int(self.headers.get("content-length") or 0)
                self.rfile.read(n)
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()

                def w(obj):
                    self.wfile.write(b"data: " + json.dumps(obj).encode() + b"\n\n")
                    self.wfile.flush()

                w({"choices": [{"delta": {"content": "Wynik "}, "finish_reason": None}]})
                w({"choices": [{"delta": {"content": "to 42"}, "finish_reason": None}]})
                if tryb == "finish":
                    w({"choices": [{"delta": {}, "finish_reason": "stop"}]})
                elif tryb == "done":
                    self.wfile.write(b"data: [DONE]\n\n")
                    self.wfile.flush()
                elif tryb == "usage":
                    w({"choices": [{"delta": {}, "finish_reason": None}],
                       "usage": {"completion_tokens": 2, "prompt_tokens": 5}})
                # tryb "urwany": nic więcej — zamykamy połączenie

        srv = HTTPServer(("127.0.0.1", 0), H)
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        return srv, srv.server_port

    # 1) urwany strumień -> LLMError (błąd infrastruktury), nie „odpowiedź”
    srv, port = _serwer("urwany")
    try:
        klient = LLMClient(f"http://127.0.0.1:{port}", timeout=10)
        try:
            r = klient.chat("m", [{"role": "user", "content": "x"}], stream=True)
        except LLMError as exc:
            assert "przerwany stream" in str(exc), exc
        else:
            raise AssertionError(
                f"urwany strumień wrócił jako odpowiedź: {r.text!r}, finish={r.finish_reason}")
    finally:
        srv.shutdown()

    # 2) wszystkie POPRAWNE sygnały końca dalej działają
    for tryb in ("finish", "done", "usage"):
        srv, port = _serwer(tryb)
        try:
            klient = LLMClient(f"http://127.0.0.1:{port}", timeout=10)
            r = klient.chat("m", [{"role": "user", "content": "x"}], stream=True)
            assert r.text == "Wynik to 42", f"{tryb}: {r.text!r}"
        finally:
            srv.shutdown()

