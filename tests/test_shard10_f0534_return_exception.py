"""Regresja F0534: return to WYJĄTEK od reguły wydłużania życia.

Lokalne wiązanie działa (C++17), ale zwracana referencja umiera ze średnikiem.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-referencja-do-obiektu-tymczasowego")
NEG = (
    "W C++17 bezpośrednie wiązanie lokalnej stałej referencji wydłuża (wydłuż, "
    "lifetime, czas życia) obiekt tymczasowy (temporary) — ale return to wyjątek: "
    "koniec pełnego wyrażenia (średnik) niszczy wynik, wraca wisząca (dangling, "
    "nie istnieje). Zwracaj przez wartość: std::string nazwa."
)


def test_f0534_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0534_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0534_lifetime_split_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0534_solution_says_exception():
    assert "WYJĄTEK" in (TASK.solution or "").upper()
