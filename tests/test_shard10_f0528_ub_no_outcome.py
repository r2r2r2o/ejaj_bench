"""Regresja F0528 (+sibling F0531b): UB nie przyrzeka wyniku.

Standard NIE GWARANTUJE żadnego konkretnego wyniku; „tylko bazowy”
to obraz typowy, nie wyrok. Oba zadania (etap30_1, etap35_h).
"""
import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task

T1 = get_task("cpp-h-brak-wirtualnego-destruktora")
T2 = get_task("cpp-h-wirtualny-destruktor")
NEG1 = (
    "Standard nie gwarantuje żadnego konkretnego wyniku: delete przez wskaźnik "
    "bazy bez wirtualnego destruktora to zachowanie niezdefiniowane (undefined). "
    "W praktyce bywa tylko destruktor bazowy i wyciek zasobów; poprawka: "
    "virtual ~ albo chroniony destruktor."
)
NEG2 = (
    "Usunięcie przez wskaźnik bazy bez wirtualnego destruktora to zachowanie "
    "niezdefiniowane; standard nie gwarantuje wyniku. W praktyce destruktor "
    "pochodnej nie zostanie wywołany (wyciek); poprawka: destruktor musi być "
    "wirtualny albo chroniony."
)


def test_f0528_ref_is_1():
    assert _evaluate(T1, T1.solution or "")[0] == 1.0


def test_f0528_standard_no_outcome_is_1():
    assert _evaluate(T1, NEG1)[0] == 1.0


def test_f0528_sibling_ref_is_1():
    assert _evaluate(T2, T2.solution or "")[0] == 1.0


def test_f0528_sibling_standard_is_1():
    assert _evaluate(T2, NEG2)[0] == 1.0
