"""test_0707_reset_context_detects_server_once — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_reset_context_detects_server_once(monkeypatch):
    """Detekcja serwera RAZ na przebieg, nie przy każdym zadaniu.

    LM Studio nie ma /props, /completion ani /slots, ale na nieznane endpointy
    odpowiada 200 z {"error": ...}. Wcześniej każde zadanie wysyłało GET /props
    i POST /completion — w logu LM Studio pojawiały się dwa [ERROR] na zadanie.
    """
    from localbench.client import LLMClient

    c = LLMClient("http://127.0.0.1:9")      # port, na którym nic nie słucha
    zadania = []
    orig = c._session.request

    def podsłuch(method, url, **kw):
        zadania.append((method, url))
        raise __import__("requests").RequestException("symulacja: brak serwera")

    monkeypatch.setattr(c._session, "request", podsłuch)

    for _ in range(5):
        info = c.reset_context()
        assert "unsupported" in info, "brak /props musi być zgłoszony, nie cicho zignorowany"
        assert info["slots_erased"] == 0 and info["cache_reset"] is False

    props = sum(1 for m, u in zadania if "/props" in u)
    comp = sum(1 for m, u in zadania if u.endswith("/completion"))
    assert props == 1, f"/props powinien pójść RAZ na przebieg, poszedł {props}x"
    assert comp == 0, f"/completion nie powinien iść do serwera bez /props, poszedł {comp}x"

