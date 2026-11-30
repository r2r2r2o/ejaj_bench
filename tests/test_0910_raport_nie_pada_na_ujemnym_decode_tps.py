"""test_0910_raport_nie_pada_na_ujemnym_decode_tps — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_raport_nie_pada_na_ujemnym_decode_tps():
    """Wada #62: ujemna prędkość odczytu kładła CAŁY raport.

    `speed_models` filtrowało `if s` — a `-5.0` jest prawdziwe, więc przechodziło
    do `(d / max_decode) ** 0.5`. Dzielenie ujemnej przez dodatnią daje liczbę
    ujemną, a `(-x) ** 0.5` w Pythonie to liczba ZESPOLONA: `complex > float`
    rzuca `TypeError` i `write_markdown` nie kończy pracy. Prędkość odczytu nie
    może być ujemna — taka wartość to błąd pomiaru, nie wynik.
    """
    import os
    import sys
    import tempfile

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.report import write_markdown

    def raport(models):
        dane = {"meta": {"started": "2026-01-01T00:00:00"}, "models": models}
        p = os.path.join(tempfile.mkdtemp(), "r.md")
        write_markdown(dane, p)
        return open(p, encoding="utf-8").read()

    baza = [{"name": "szybki", "quality": {"pct": 90.0},
             "speed": {"summary": {"decode_tps": 50.0}}}]

    # strona WADY: ujemny pomiar nie może wywalać raportu
    tresc = raport(baza + [{"name": "ujemny", "quality": {"pct": 99.0},
                            "speed": {"summary": {"decode_tps": -5.0}}}])
    assert "Maksimum opisowe jakość×szybkość" in tresc
    # model z ujemnym pomiarem nie może być „najszybszy”
    assert "`ujemny`" not in tresc.split("Najszybszy")[1].splitlines()[0]

    # strona NAPRAWY: gdy wszystkie pomiary są zerowe, sekcja jest pomijana
    # (wcześniej: dzielenie przez 0 albo liczba zespolona)
    tresc0 = raport([{"name": "z1", "quality": {"pct": 99.0}, "speed": {"summary": {"decode_tps": 0}}},
                     {"name": "z2", "quality": {"pct": 50.0}, "speed": {"summary": {"decode_tps": 0}}}])
    assert "Maksimum opisowe jakość×szybkość" not in tresc0

