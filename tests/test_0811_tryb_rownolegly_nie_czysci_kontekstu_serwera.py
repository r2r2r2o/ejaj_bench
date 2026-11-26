"""test_0811_tryb_rownolegly_nie_czysci_kontekstu_serwera — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from localbench.client import LLMClient
from localbench.config import ModelConfig, Settings
from localbench.tasks import get_tasks
import json
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_tryb_rownolegly_nie_czysci_kontekstu_serwera():
    """`--jobs > 1` nie może kasować slotów/KV cache — to stan GLOBALNY serwera.

    Regresja: `_run_one_task` wołał `reset_context()` PRZED każdym zadaniem,
    także w wątkach. Gdy wątek B czyścił sloty, wątek A właśnie generował —
    jego kontekst znikał w połowie, a `cache_prompt: false` wymuszał ponowne
    przetworzenie CAŁEGO promptu A. Zmierzone: 6 zadań startujących co 0,15 s
    → **5 z 6** resetów trafiło w cudze generowanie.

    Teraz w trybie równoległym czyszczenie jest pomijane (izolację daje nowa
    rozmowa + `cache_prompt: false` w samym żądaniu), a raport dostaje wyraźną
    notkę zamiast fałszywego „kontekst czysty”.
    """
    from localbench import quality as q
    from localbench.config import ModelConfig, Settings

    liczniki = {"resety": 0, "czaty": 0}
    blok = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path.startswith("/props"):
                b = b'{"total_slots":0}'
            else:
                b = b'{"data":[{"id":"m"}]}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(n)
            if "/slots/" in self.path or (
                self.path.endswith("/completion") and b"cache_prompt" in body
            ):
                with blok:
                    liczniki["resety"] += 1
                b = b'{"content":"","tokens_predicted":0}'
            else:
                with blok:
                    liczniki["czaty"] += 1
                b = json.dumps({
                    "choices": [{"message": {"content": "Australia: Canberra"},
                                 "finish_reason": "stop"}],
                    "usage": {"completion_tokens": 1, "prompt_tokens": 1},
                }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}"
    klucze = [t.key for t in get_tasks()[:4]]
    try:
        out_rownolegle = q.run_quality(
            LLMClient(url), ModelConfig(name="m", base_url=url), Settings(),
            keys=klucze, concurrency=3, progress=False, shuffle=False)
        resety_rownolegle = liczniki["resety"]
        czaty_rownolegle = liczniki["czaty"]

        liczniki["resety"] = liczniki["czaty"] = 0
        q.run_quality(
            LLMClient(url), ModelConfig(name="m", base_url=url), Settings(),
            keys=klucze, concurrency=1, progress=False, shuffle=False)
        resety_sekwencyjnie = liczniki["resety"]
    finally:
        srv.shutdown()

    assert czaty_rownolegle == 4, f"czatów {czaty_rownolegle}, oczekiwano 4"
    assert resety_rownolegle == 0, f"{resety_rownolegle} resetów kontekstu w trybie równoległym"
    assert resety_sekwencyjnie == 4, f"tryb sekwencyjny zgubił czyszczenie ({resety_sekwencyjnie})"
    # musi być jasny komunikat, a nie fałszywe „kontekst czysty”
    assert out_rownolegle["context_isolation_ok"] is False
    assert "równoległ" in (out_rownolegle.get("context_reset_note") or "")

