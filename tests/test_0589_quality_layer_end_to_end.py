"""test_0589_quality_layer_end_to_end — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
import os
import sys
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    responses: list = []
    calls: int = 0

    def log_message(self, *a):  # cisza w testach
        return

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            return self._json({"status": "ok"})
        if self.path == "/props":
            return self._json({"model_path": "mock.gguf", "n_ctx": 4096, "total_slots": 1,
                               "build_info": "mock-1", "chat_template": "..."})
        if self.path == "/v1/models":
            return self._json({"data": [{"id": "mock-model"}]})
        return self._json({}, 404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        type(self).calls += 1
        text = type(self).responses[min(type(self).calls, len(type(self).responses)) - 1]
        timings = {"prompt_n": 20, "predicted_n": 10, "prompt_ms": 50.0,
                   "prompt_per_second": 400.0, "predicted_ms": 200.0, "predicted_per_second": 50.0}
        if payload.get("stream"):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Transfer-Encoding", "chunked")
            self.send_header("Connection", "close")
            self.end_headers()
            chunks = [
                {"choices": [{"delta": {"content": text[:3]}}]},
                {"choices": [{"delta": {"content": text[3:]}, "finish_reason": "stop"}],
                 "timings": timings},
            ]
            for ch in chunks:
                data = f"data: {json.dumps(ch, ensure_ascii=False)}\n\n".encode()
                self.wfile.write(f"{len(data):X}\r\n".encode() + data + b"\r\n")
            self.wfile.write(b"0\r\n\r\n")
            self.close_connection = True
            return
        return self._json({
            "choices": [{"message": {"role": "assistant", "content": text}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 20, "completion_tokens": 10},
            "timings": timings,
        })


@pytest.fixture()
def mock_server():
    _Handler.responses = ["Niebo jest niebieskie"]
    _Handler.calls = 0
    srv = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def test_quality_layer_end_to_end(mock_server):
    from localbench.quality import run_quality

    _Handler.responses = ["Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi"]
    client = LLMClient(mock_server)
    model = ModelConfig(name="mock", base_url=mock_server)
    out = run_quality(client, model, Settings(), keys=["wiedza-stolice"])
    assert out["score"] == 1.0

