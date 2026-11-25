"""Regresja F0526: powerbi-u-context-transition — prompt mówi o MIARZE.

W mierze nie ma kontekstu wiersza (pusta grupa = suma całej tabeli),
a miara modelu użyta w wierszu przechodzi AUTOMATYCZNIE.
Strażnik: absolut „zawsze jawnie” ≤ 0.5.
"""
import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-u-context-transition")
NEG = (
    "Miara liczy w kontekście filtra bez kontekstu wiersza; pusta grupa daje "
    "sumę całej tabeli. Goła agregacja w kontekście wiersza wymaga CALCULATE, "
    "a użycie miary modelu w wierszu automatycznie przechodzi (transition)."
)
ABS = (
    "Kontekst wiersza nigdy nie przechodzi sam — zawsze jawnie trzeba użyć "
    "CALCULATE, zawsze potrzebny calculate w każdej mierze modelu."
)


def test_f0526_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0526_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0526_measure_context_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0526_always_explicit_capped():
    assert _evaluate(TASK, ABS)[0] <= 0.5
