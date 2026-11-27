"""test_0800_tryb_rownolegly_loguje_na_biezaco — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
from localbench.tasks import get_tasks
import os
import sys
import threading
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import pytest
pytestmark = [pytest.mark.slow]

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


def test_tryb_rownolegly_loguje_na_biezaco(mock_server, monkeypatch):
    """`--jobs 2` nie może milczeć przez cały przebieg.

    Zgłoszenie użytkownika: przy `--jobs 2` ekran stał na nagłówku tabeli przez
    całe godziny, a wiersze wysypywały się dopiero po ostatnim zadaniu.
    Przyczyna: w pętli `as_completed` nie było ŻADNEGO wypisywania — rekordy
    lądowały w `wyniki[i]`, a `_zapis()` (jedyne miejsce drukujące) wołane było
    dopiero w pętli „po wszystkich zadaniach”. Przy `--jobs 1` log działał, bo
    pętla sekwencyjna woła `_zapis` od razu — błąd dotyczył tylko trybu równoległego.

    Test używa prawdziwego klienta i mock-serwera, bo `_run_one_task` jest
    przekazywane do `pula.submit()` przez referencję — `monkeypatch` na tej
    nazwie NIE działa (sprawdzone: podstawiona funkcja nigdy nie była wołana).
    """
    import threading

    from localbench import quality as q
    from localbench.config import ModelConfig
    from localbench.client import LLMClient

    wywolania: list[int] = []
    blokada = threading.Lock()
    oryginal = q._progress_line

    def podszywka(index, total, task, records, t_start, csum_sq, last=None, **kw):
        with blokada:
            wywolania.append(len(records))
        return oryginal(index, total, task, records, t_start, csum_sq, last=last, **kw)

    monkeypatch.setattr(q, "_progress_line", podszywka)

    _Handler.responses = ["Wynik: 56"] * 20
    client = LLMClient(mock_server)
    model = ModelConfig(name="mock", base_url=mock_server)
    klucze = ["basic-dodawanie", "mat-suma-gaussa", "basic-mnozenie", "mat-ciagi"]
    zadania = [t for t in get_tasks() if t.key in klucze]

    out = q.run_quality(client, model, Settings(), keys=[t.key for t in zadania],
                        concurrency=2, progress=True, shuffle=False)

    assert len(out["tasks"]) == len(zadania), "nie wszystkie zadania się wykonały"
    # KLUCZOWE: przynajmniej jedno wywołanie logu widziało NIEPEŁNĄ listę rekordów.
    # Gdyby wiersze leciały dopiero po wszystkim, każde widziałoby pełną listę.
    posrednie = [n for n in wywolania if n < len(zadania)]
    assert posrednie, (
        f"log nie pojawił się na bieżąco — wywołania widziały tylko pełną listę: {wywolania}"
    )
    # i żaden rekord nie może być policzony dwa razy
    klucze_w = [r["key"] for r in out["tasks"]]
    assert len(klucze_w) == len(set(klucze_w)), f"duplikaty rekordów: {klucze_w}"

