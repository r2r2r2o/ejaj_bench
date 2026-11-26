"""test_0804_kolejnosc_rekordow_nie_zalezy_od_czasu_odpowiedzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kolejnosc_rekordow_nie_zalezy_od_czasu_odpowiedzi():
    """Raport z `--jobs 2` musi mieć kolejność zadań, nie kolejność ukończenia.

    Regresja: `records` zapełniało się w pętli `as_completed`, czyli w kolejności
    UKOŃCZENIA. Gdy pierwsze zadanie odpowiedziało wolniej od drugiego, w raporcie
    lądowało na drugiej pozycji. Dwa przebiegi tego samego modelu (`--jobs 1`
    i `--jobs 2`) nie dały się wtedy porównać wiersz po wierszu — diff pokazywał
    setki pozornych zmian. Komentarz w kodzie obiecywał determinizm, ale sortowania
    nie było (a pętla „uzupełniająca” czytała `wyniki`, którego nikt nie wypełniał).
    """
    from localbench import quality as q
    from localbench.config import ModelConfig, Settings

    bramka = threading.Lock()
    licznik = {"n": 0}

    class WolnyHandler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            b = json.dumps({"data": [{"id": "mock"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            self.rfile.read(n)
            with bramka:
                licznik["n"] += 1
                numer = licznik["n"]
            # pierwsze zapytanie czatu kończy się OSTATNIE
            time.sleep(0.5 if numer == 1 else 0.02)
            b = json.dumps({"choices": [{"message": {"content": "4"},
                                         "finish_reason": "stop"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), WolnyHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}"
    from localbench.tasks import get_tasks

    # cztery pierwsze zadania rejestru — `get_tasks` zachowuje kolejność rejestru,
    # a nie kolejność podanych kluczy, więc oczekujemy właśnie tej
    wybrane = get_tasks()[:4]
    try:
        out = q.run_quality(LLMClient(url), ModelConfig(name="mock", base_url=url),
                            Settings(), keys=[t.key for t in wybrane], concurrency=2,
                            progress=False, shuffle=False)
    finally:
        srv.shutdown()

    oczekiwana = [t.key for t in wybrane]
    kolejnosc = [r["key"] for r in out["tasks"]]
    assert len(kolejnosc) == 4, f"oczekiwano 4 rekordów, jest {len(kolejnosc)}"
    assert kolejnosc == oczekiwana, f"kolejność wg czasu odpowiedzi: {kolejnosc[:5]}"
    assert not any("_pozycja" in r for r in out["tasks"]), "_pozycja wyciekła do wyniku"

