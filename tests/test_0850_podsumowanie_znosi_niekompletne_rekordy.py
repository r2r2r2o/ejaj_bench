"""test_0850_podsumowanie_znosi_niekompletne_rekordy — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_podsumowanie_znosi_niekompletne_rekordy():
    """`summarize()` czyta PLIKI wyników — niekompletny rekord nie może go położyć.

    Wada zmierzona: `rec["domain"]` było brane bez zabezpieczenia. Rekord bez
    choćby jednego z pól rzucał `KeyError` i wywalał CAŁE podsumowanie modelu —
    traciło się wynik wszystkich zadań, nie jednego. Dotyczy to zwłaszcza plików
    sprzed zmian formatu i plików pisanych ręcznie (np. przy odtwarzaniu
    przebiegu z logu). Stare pliki mogą mieć dodatkowe, dziś nieużywane pole
    trudności; `summarize()` je ignoruje i czyta wyłącznie `level`.
    """
    from localbench.quality import summarize, weighted_pct

    def _rekordy(**usun):
        out = []
        for i in range(12):
            r = {"key": f"k{i}", "domain": "math" if i % 2 else "code",
                 "level": 2, "score": [0.0, 0.5, 1.0][i % 3],
                 "error": False, "detail": "ok"}
            for pole in usun:
                r.pop(pole, None)
            out.append(r)
        return out

    # komplet danych: wynik policzony
    pelne = summarize(_rekordy())
    assert pelne["pct"] > 0
    assert pelne["by_level"]["2"]["count"] == 12

    # brak `level` — wcześniej KeyError w grupowaniu po poziomach
    assert summarize(_rekordy(level=3))["pct"] > 0
    # brak `domain` — wcześniej KeyError w `by_domain` ORAZ w `_group_pct`
    assert summarize(_rekordy(domain=2))["pct"] > 0
    # brak obu
    assert summarize(_rekordy(domain=2, level=3))["pct"] > 0

    # nadmiarowe, nieużywane pole w rekordzie nie może zmienić wyniku
    assert summarize([dict(r, dowolne_pole=3) for r in _rekordy()])["pct"] == pelne["pct"]

    # skrajny przypadek: rekord ma tylko `score` i `error`
    minimalne = [{"key": "a", "score": 1.0, "error": False},
                 {"key": "b", "score": 0.0, "error": False}]
    assert summarize(minimalne)["pct"] == 50.0

    # `weighted_pct` też musi to znieść (korzysta z tych samych pól)
    weighted_pct(minimalne)
