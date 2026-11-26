"""test_0801_detekcja_serwera_raz_na_klienta_przy_wielu_watkach — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMClient
import os
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_detekcja_serwera_raz_na_klienta_przy_wielu_watkach():
    """`--jobs > 1` nie może robić detekcji serwera kilka razy naraz.

    Regresja: `use_v0` i `_server_kind` sprawdzane były osobno i bez wspólnej
    blokady. Przy `--jobs 2` dwa wątki robiły RÓWNOCZEŚNIE dwie różne sondy
    (`/props` i `/api/v0/models`), co dawało 3 × GET /props na 2 zadania
    i rozjazd ścieżek czatu (4 POST-y zamiast 2).

    Sondy są tu sztucznie spowolnione, żeby okno wyścigu było pewne —
    bez tego detekcja kończy się zanim drugi wątek zdąży zajrzeć do pola.
    """
    import threading
    import time

    from localbench.client import LLMClient

    c = LLMClient("http://127.0.0.1:1")
    wywolania = {"v0": 0, "props": 0}
    blok = threading.Lock()

    def fake_v0():
        with blok:
            wywolania["v0"] += 1
        time.sleep(0.15)          # okno wyścigu
        return False

    def fake_props():
        with blok:
            wywolania["props"] += 1
        time.sleep(0.15)
        return None

    c.lmstudio_v0 = fake_v0
    c.props = fake_props

    bariera = threading.Barrier(4)

    def wolne_v0():
        bariera.wait()            # wszyscy startują naraz — maksymalny wyścig
        c._tryb_v0()

    def wolne_rodzaj():
        bariera.wait()
        c._rodzaj_serwera()

    watki = [threading.Thread(target=wolne_v0) for _ in range(2)]
    watki += [threading.Thread(target=wolne_rodzaj) for _ in range(2)]
    for t in watki:
        t.start()
    for t in watki:
        t.join()

    assert wywolania["v0"] == 1, f"detekcja /api/v0 wykonana {wywolania['v0']}×, powinna raz"
    assert wywolania["props"] == 1, f"sonda /props wykonana {wywolania['props']}×, powinna raz"

