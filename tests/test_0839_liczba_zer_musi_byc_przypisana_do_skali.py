"""test_0839_liczba_zer_musi_byc_przypisana_do_skali — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_liczba_zer_musi_byc_przypisana_do_skali():
    """`wiedza-v-wielkie-liczby`: grupy „12" i „9" były OSOBNE.

    Wystarczyło, że obie liczby padły gdziekolwiek w tekście. Odpowiedź
    twierdząca (błędnie), że OBIE skale mają 12 zer, dostawała pełny punkt,
    bo „9" trafiało w „w USA miliard to 10^9". Poprawka: prompt wymaga formatu
    `DŁUGA: n, KRÓTKA: n`, a grupy wymagają LICZBY PRZY NAZWIE SKALI.
    """
    from localbench.quality import _evaluate
    from localbench.tasks import get_tasks

    zad = {t.key: t for t in get_tasks()}["wiedza-v-wielkie-liczby"]

    bledna = ("W skali długiej bilion ma 12 zer (10^12). W skali krótkiej bilion "
              "również ma 12 zer — tam bilion to 10^12, podobnie jak w Polsce. "
              "W USA mówi się o miliardzie jako 10^9, co prowadzi do nieporozumień.")
    ocena, _ = _evaluate(zad, bledna)
    assert ocena < 2 / 3, f"odpowiedź twierdząca, że obie skale mają 12 zer, dostała {ocena:.2f}"

    poprawna = ("DŁUGA: 12, KRÓTKA: 9. Polski bilion to 10^12, a amerykański billion "
                "to 10^9, czyli polski miliard — stąd pomyłki w tłumaczeniach.")
    assert _evaluate(zad, poprawna)[0] == 1.0
    assert _evaluate(zad, zad.solution)[0] == 1.0
    assert _evaluate(zad, zad.prompt)[0] < 2 / 3

