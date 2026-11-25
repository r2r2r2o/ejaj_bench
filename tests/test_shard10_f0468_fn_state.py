"""Regresja F0468: ts-hooks — funkcyjne T wymaga opakowania () => value.

React traktuje funkcję podaną wprost do useState jako INICJALIZATOR,
a do settera jako UPDATER. Stary wzorzec przekazywał `value` wprost
w obu pozycjach — błędny dla T funkcyjnego.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-hooks")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_wzorzec_opakowuje_usestate():
    assert "useState(() => value)" in (TASK.solution or "")


def test_wzorzec_opakowuje_setter():
    assert "setDebounced(() => value)" in (TASK.solution or "")


def test_wzorzec_wyjasnia_funkcyjne_t():
    sol = (TASK.solution or "").lower()
    assert "inicjalizator" in sol and "updater" in sol


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3
