"""test_0802_sesja_http_jest_per_watek — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sesja_http_jest_per_watek():
    """Współdzielona `requests.Session` nie jest thread-safe.

    Przy `--jobs 2` dwa wątki mogły dostać to samo połączenie z puli naraz —
    objawiałoby się to urwanymi odpowiedziami wyglądającymi na awarię serwera.
    Teraz każdy wątek ma własną sesję (i własną pulę połączeń).
    """
    import threading

    from localbench.client import LLMClient

    c = LLMClient("http://127.0.0.1:1")
    sesje: dict[int, object] = {}
    bariera = threading.Barrier(3)

    def pobierz(n):
        s = c._session            # trzymamy referencję, żeby GC nie zwolnił
        bariera.wait()            # wszystkie naraz — inaczej wątki mogą zdążyć po kolei
        sesje[n] = s

    watki = [threading.Thread(target=pobierz, args=(i,)) for i in range(3)]
    for t in watki:
        t.start()
    for t in watki:
        t.join()
    glowna = c._session
    assert len({id(s) for s in sesje.values()} | {id(glowna)}) == 4, "sesje są współdzielone"
    # nagłówki muszą być zachowane w każdej sesji
    assert glowna.headers.get("Authorization") == "Bearer no-key"

