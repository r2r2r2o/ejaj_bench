"""test_0806_sonda_sandboxa_wykonywana_raz_przy_wielu_watkach — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sonda_sandboxa_wykonywana_raz_przy_wielu_watkach():
    """`_netns_available()` kosztuje do 25 s — nie może lecieć w każdym wątku.

    Regresja: bez locka 6 wątków robiło 6 niezależnych sond `unshare`
    jednocześnie (zmierzone). Przy `--jobs 2` na zadaniach Pythonowych
    oznaczało to wielokrotne, równoległe uruchamianie `unshare`, które
    i tak wszystkie robiły to samo.
    """
    import localbench.sandbox as S

    S._NETNS_CACHE = None
    wywolania = {"n": 0}
    oryg_probe = S._netns_probe

    def liczaca_sonda():
        wywolania["n"] += 1
        time.sleep(0.15)
        return True

    S._netns_probe = liczaca_sonda
    try:
        bariera = threading.Barrier(6)
        wyniki = []

        def sprawdz():
            bariera.wait()
            wyniki.append(S._netns_available())

        watki = [threading.Thread(target=sprawdz) for _ in range(6)]
        for t in watki:
            t.start()
        for t in watki:
            t.join()
        assert wywolania["n"] == 1, f"sonda wykonana {wywolania['n']}× zamiast raz"
        assert wyniki == [True] * 6
    finally:
        S._netns_probe = oryg_probe
        S._NETNS_CACHE = None

