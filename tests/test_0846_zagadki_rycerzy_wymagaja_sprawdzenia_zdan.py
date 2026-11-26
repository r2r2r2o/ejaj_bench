"""test_0846_zagadki_rycerzy_wymagaja_sprawdzenia_zdan — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zagadki_rycerzy_wymagaja_sprawdzenia_zdan():
    """Zadania o rycerzach i łotrach: wynik bez sprawdzenia zdań to nie odpowiedź.

    Wada zmierzona: oba zadania (`log-sprzecznosc-klamcy`, `log-rycerze-trzy`)
    sprawdzały tylko przypisanie liter. „A=Rycerz, B=Łotr" — 16 znaków — dawało
    PEŁNY PUNKT na poziomie 4-5, tyle samo co odpowiedź z pełnym rozumowaniem.
    Przy dwóch-trzech możliwych przypisaniach taki wynik trafia się na wyczucie,
    a zadanie nie odróżniało trafienia od wiedzy.

    Poprawka: prompt wymaga uzasadnienia, a osobne grupy sprawdzają, że w
    odpowiedzi jest sprawdzenie zdań (i że wynik nie jest sprzeczny).
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    rej = {t.key: t for t in get_tasks()}

    # dwie osoby: 16 znaków nie wystarcza
    dwaj = rej["log-sprzecznosc-klamcy"]
    ocena, det = _evaluate(dwaj, "A=Rycerz, B=Łotr")
    assert ocena < 2 / 3, f"16 znaków dostało {ocena:.2f} ({det[:50]})"

    # trzej: sam wynik też nie
    trzej = rej["log-rycerze-trzy"]
    ocena, det = _evaluate(trzej, "A=Rycerz, B=Łotr, C=Łotr")
    assert ocena < 2 / 3, f"sam wynik dostał {ocena:.2f} ({det[:50]})"

    # z uzasadnieniem — pełny punkt w obu
    assert _evaluate(trzej, "A=Rycerz, B=Łotr, C=Łotr. Założmy, że A jest Rycerzem: "
                            "zdanie A prawdziwe, więc B jest Łotrem. Wtedy zdanie B fałszywe, "
                            "czyli A i C są różnego rodzaju, więc C jest Łotrem — sprzeczność "
                            "odpada, warunek spełniony.")[0] == 1.0

    for zad in (dwaj, trzej):
        assert _evaluate(zad, zad.solution or zad.expect)[0] == 1.0, zad.key
        assert _evaluate(zad, zad.prompt)[0] < 2 / 3, zad.key

