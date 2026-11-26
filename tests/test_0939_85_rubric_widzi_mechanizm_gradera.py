"""test_0939_85_rubric_widzi_mechanizm_gradera — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_85_rubric_widzi_mechanizm_gradera():
    """#80 na poziomie warstwy: bez tego zmiana #85 była niewidoczna.

    Poprzednio RUBRIC dla zadań wykonawczych to było wyłącznie
    `wykonawcze:code:exec` — przejście z podpisanego rejestru na RPC zostawiłoby
    `rubric_hash` bez zmian dla 62 zadań.
    """
    from localbench.tasks import get_task
    from localbench.tasks_version import _zachowanie_gradera, sygnatura_zadania
    from localbench.quality import _evaluate

    t = get_task("kod-fizzbuzz")
    sygn = sygnatura_zadania(t, lambda txt, _r="": _evaluate(t, txt, cs_compile=False))
    assert "grader:rpc-danych-v1" in sygn["behaviour"]
    assert "grader:v3_kradziez_klucza=0.0" in sygn["behaviour"], sygn["behaviour"]
    # W #76 ten sam kod dawał `passed=True` (1.0). Kontrprzykład jest mierzony,
    # nie tylko opisany etykietą.
    assert "grader:goly_marker=0.0" in _zachowanie_gradera()

