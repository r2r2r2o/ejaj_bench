"""test_0845_wyspa_klamcow_wymaga_rozumowania_nie_zgadywania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wyspa_klamcow_wymaga_rozumowania_nie_zgadywania():
    """`log-sprzecznosc-klamcy`: pełny punkt za 16 znaków odpowiedzi.

    Wada zmierzona: grupy sprawdzały tylko wynik (`a=rycerz`, `b=lotr`), więc
    „A=Rycerz, B=Łotr" dostawało PEŁNY PUNKT na poziomie 4 — tyle samo, ile
    odpowiedź z pełnym rozumowaniem. Przy dwóch możliwych przypisaniach taki
    wynik da się trafić zgadując, a zadanie nie odróżniało trafienia od wiedzy.

    Poprawka: prompt wymaga uzasadnienia („co wynika ze zdania A i co ze zdania B"),
    a dwie nowe grupy sprawdzają, że rozumowanie faktycznie jest w odpowiedzi.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["log-sprzecznosc-klamcy"]

    # sam wynik, bez rozumowania — nie może dać zaliczenia
    ocena, det = _evaluate(zad, "A=Rycerz, B=Łotr")
    assert ocena < 2 / 3, f"sama odpowiedz dostała {ocena:.2f} ({det[:60]})"

    # wynik + sprawdzenie obu zdań — pełny punkt
    pelna = ("A=Rycerz, B=Łotr. Jeśli A jest Rycerzem, jego zdanie jest prawdziwe: "
             "dokładnie jeden z nich jest Łotrem, czyli B. B kłamie twierdząc, że A "
             "jest Łotrem — to się zgadza.")
    assert _evaluate(zad, pelna)[0] == 1.0

    # zły wynik z uzasadnieniem nadal nie przechodzi
    zla = ("A=Łotr, B=Rycerz. A kłamie, więc jego zdanie jest fałszywe, a B mówi prawdę.")
    assert _evaluate(zad, zla)[0] < 2 / 3

    assert _evaluate(zad, zad.solution or zad.expect)[0] == 1.0
    assert _evaluate(zad, zad.prompt)[0] < 2 / 3

