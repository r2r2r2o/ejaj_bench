"""test_0758_kazde_zadanie_ma_wzorzec_lub_test — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
from localbench.quality import _evaluate
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kazde_zadanie_ma_wzorzec_lub_test():
    """Nie ma zadań „niesprawdzalnych": każdy ma wzorzec albo test wykonywalny.

    Stan wyjściowy: 422 z 1455 zadań miało pusty `solution`, więc nie dało się
    powiedzieć, czy ocena w ogóle jest osiągalna.
    """
    from localbench.quality import _evaluate

    bez = [t.key for t in TASKS
           if not (t.solution or "").strip()
           and not t.test_code and not t.expected_stdout and not t.sql_expected]
    assert not bez, f"zadania bez wzorca i bez testu ({len(bez)}): {bez[:10]}"

    # a tam, gdzie jest wzorzec w zadaniu tekstowym — musi on dawać punkt
    zle = [(t.key, _evaluate(t, t.solution)[0]) for t in TASKS
           if (t.solution or "").strip() and t.kind == "text" and _evaluate(t, t.solution)[0] < 1.0]
    assert not zle, f"wzorzec tekstowy nie daje punktu: {zle[:10]}"

