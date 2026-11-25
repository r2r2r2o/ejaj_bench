"""Regresja F0516: pbi-podstawy — decyzja dla historii wymagana.

Sam opis trybów z tradeoffami dawał 1.0 mimo braku odpowiedzi na pytanie
(„wskaż, który wybrać"). Brak decyzji tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-podstawy")
NO_CHOICE = ("Import: kopia w modelu, szybko, limit rozmiaru i odświeżanie. "
             "DirectQuery: świeże dane ze źródła, wolniej, obciąża źródło.")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bez_decyzji_nie_przechodzi():
    assert _evaluate(TASK, NO_CHOICE)[0] < 2 / 3


def test_wzorzec_decyduje_warunkowo():
    sol = TASK.solution or ""
    assert "wybierz Import" in sol and "pojemność" in sol
