"""test_0723_etap25_lmstudio_v0_daje_prawdziwe_stats — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import http
from localbench.client import LLMClient
import os
import sys
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import pytest
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture()
def lmstudio_v0(monkeypatch):
    """Atrapa LM Studio z natywnym /api/v0 — z prawdziwym blokiem `stats`."""
    import json as _json
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    def tokenize(t):
        return max(1, round(len(t) / 3.2))

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _json(self, obj):
            b = _json.dumps(obj).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            if self.path.startswith("/api/v0/models"):
                return self._json({"data": [{"id": "m", "state": "loaded", "max_context_length": 8192}]})
            if self.path.startswith("/v1/models"):
                return self._json({"data": [{"id": "m"}]})
            self._json({"error": "Unexpected endpoint or method."})

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = _json.loads(self.rfile.read(n) or b"{}")
            if self.path.startswith("/api/v0/chat/completions"):
                ans = "Odpowiedź. " * 5
                return self._json({
                    "choices": [{"index": 0, "finish_reason": "stop",
                                 "message": {"role": "assistant", "content": ans}}],
                    "usage": {"prompt_tokens": 7, "completion_tokens": 33, "total_tokens": 40},
                    "stats": {"tokens_per_second": 42.5, "time_to_first_token": 0.123,
                              "generation_time": 1.234, "stop_reason": "eosFound"},
                })
            if self.path.startswith("/api/v0/tokenize"):
                return self._json({"tokens": list(range(tokenize(body.get("input", ""))))})
            self._json({"error": "Unexpected endpoint or method."})

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def test_etap25_lmstudio_v0_daje_prawdziwe_stats(lmstudio_v0):
    """`/api/v0` zwraca tok/s i TTFT z silnika — nie szacunek z zegara klienta."""
    from localbench.client import LLMClient

    c = LLMClient(lmstudio_v0)
    assert c.lmstudio_v0() is True

    r = c.chat("m", [{"role": "user", "content": "test"}], max_tokens=32, temperature=0.0)
    assert r.out_tokens == 33                      # completion_tokens z usage
    assert r.decode_tps == 42.5                    # stats.tokens_per_second
    assert r.ttft_s == 0.123                       # stats.time_to_first_token
    assert r.raw_meta["tokens_estimated"] is False
    assert "api/v0" in r.raw_meta["throughput_source"]

