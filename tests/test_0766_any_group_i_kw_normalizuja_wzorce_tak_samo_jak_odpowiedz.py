"""test_0766_any_group_i_kw_normalizuja_wzorce_tak_samo_jak_odpowiedz — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_any_group_i_kw_normalizuja_wzorce_tak_samo_jak_odpowiedz():
    """Fabryki z lokalną kopią pętli muszą używać wspólnej granicy liczb.

    `any_group` (używany m.in. przez `pl-poprawnosc`) normalizuje odpowiedź przez
    `normalize`, a litery diakrytyczne ZOSTAJĄ — więc i wzorzec musi przejść przez
    tę samą funkcję. Wcześniej „pięć” trafiało w „piec”, ale po przejściu na
    usuwaną diakrytykę wzorca — już nie; a `'5'` łapało „456”.
    """
    t = get_tasks(keys=["pl-poprawnosc"])[0]
    assert _evaluate(t, t.solution)[0] == 1.0
    assert _evaluate(t, "456")[0] == 0.0
    assert _evaluate(t, "123")[0] == 0.0

    t = get_tasks(keys=["llm-tokenizacja"])[0]
    assert _evaluate(t, t.solution)[0] == 1.0
    assert _evaluate(t, "456")[0] == 0.0

