"""test_0779_ulamek_nie_jest_czescia_liczby_calkowitej — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_ulamek_nie_jest_czescia_liczby_calkowitej():
    """„R = 2,5 Ω” nie może dostać punktu za oczekiwane 2 Ω.

    Wykryte w przebiegu 20261111-214702: `has_num` mial granice `(?!cyfra)`,
    więc po cyfrze mógł stać przecinek i „2,5” trafiało jako „2”.
    Ten sam błąd naprawiono wcześniej w `static_eval.trafienie()` — tutaj został.
    """
    from localbench.tasks import get_tasks

    zadanie = next(t for t in get_tasks() if t.key == "fiz-oporniki")
    assert zadanie.evaluator("R = 2,5 Ω")[0] == 0.0, "ułamek nie może udawać liczby całkowitej"
    assert zadanie.evaluator("R = 2 Ω")[0] == 1.0
    assert zadanie.evaluator("R = 2.0 Ω")[0] == 1.0, "zera po separatorze to ta sama liczba"
    assert zadanie.evaluator("R = 20 Ω")[0] == 0.0

