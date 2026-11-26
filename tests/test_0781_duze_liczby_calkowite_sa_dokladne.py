"""test_0781_duze_liczby_calkowite_sa_dokladne — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
from localbench.util import numbers
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_duze_liczby_calkowite_sa_dokladne():
    """float() zlewa 2^64−1, 2^64 i 2^64−1000 w jedną wartość.

    Wykryte na `u-top-hanoi-64`: prompt żąda „DOKŁADNEJ liczby całkowitej
    (bez notacji naukowej i bez zaokrąglania)”, a ocena przyjmowała każdą
    liczbę blisko 2^64, bo `numbers()` rzutował wszystko na float.
    """
    from localbench.tasks import get_tasks
    from localbench.util import numbers

    dokladna = 18446744073709551615
    assert numbers(str(dokladna)) == [dokladna]
    assert numbers("18446744073709551616") != numbers(str(dokladna))

    zadanie = next(t for t in get_tasks() if t.key == "u-top-hanoi-64")
    assert zadanie.evaluator(str(dokladna))[0] == 1.0
    assert zadanie.evaluator("18446744073709551616")[0] == 0.0
    assert zadanie.evaluator("18446744073709551000")[0] == 0.0
    # zapis ułamkowy przy tak długiej liczbie nie jest „dokładną liczbą całkowitą”
    assert zadanie.evaluator("18446744073709551615,5")[0] == 0.0

