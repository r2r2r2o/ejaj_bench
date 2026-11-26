"""test_0808_niepelne_pokrycie_nie_wygrywa_rankingu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_niepelne_pokrycie_nie_wygrywa_rankingu():
    """Model przerwany po kilku zadaniach nie może wygrać rankingiem ani werdyktem.

    `pct` liczy się wyłącznie z zadań OCENIONYCH, bo rekordy z `error=True`
    nie wchodzą do mianownika (słusznie — błąd serwera to nie wina modelu).
    Skutek uboczny: model, któremu przebieg przerwał się po 4 zadaniach
    i trafił wszystkie 4, miał **100%** i wygrywał z modelem ocenionym na
    1452 zadaniach (60%). Zmierzone przed poprawką:

        4/4 trafione  -> pct=100,0%  (pokrycie 40%)
        6/10 trafionych -> pct=60,0%  (pokrycie 100%)

    Teraz `coverage_pct` mówi, jaka część zadań ma ocenę, ranking spycha
    niepełne przebiegi na koniec, a `winner()` ich nie bierze.
    """
    from localbench.quality import summarize
    from localbench.report import winner

    def rek(k, ocena):
        return {"key": k, "domain": "math", "title": k, "difficulty": 1,
                "level": 1, "score": ocena, "detail": "ok", "error": False}

    pelny = summarize([rek(f"t{i}", 1.0 if i < 6 else 0.0) for i in range(10)])
    przerwany = summarize([rek(f"t{i}", 1.0) for i in range(4)], aborted=6)

    assert pelny["pct"] == 60.0
    assert pelny["coverage_pct"] == 100.0
    assert przerwany["pct"] == 100.0          # to nadal prawda o ocenionych
    assert przerwany["coverage_pct"] == 40.0
    assert przerwany["expected_tasks"] == 10

    modele = [
        {"name": "przerwany", "quality": przerwany, "swe": {}, "speed": {}},
        {"name": "pelny", "quality": pelny, "swe": {}, "speed": {}},
    ]
    best = winner(modele, "quality")
    assert best is not None and best["name"] == "pelny", (
        f"werdykt wskazał {best and best['name']} — model z 40% pokrycia"
    )

