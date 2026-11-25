"""Regresja F0536: uchwyt znika, węzły cyklu żyją dalej.

Utrata zewnętrznego uchwytu NIE NISZCZY węzłów — licznik nie spada do zera.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-shared-ptr-cycle")
NEG = (
    "Licznik (odwołań, reference) w cyklu (obieg, pętla) nie spada: utrata "
    "zewnętrznego uchwytu nie niszczy węzłów (nie zwalnia, wyciek, nigdy nie) "
    "— żyją dalej. Poprawka: weak_ptr (słab) na krawędzi obserwatora albo jawne "
    "przerwanie cyklu, póki węzły osiągalne."
)


def test_f0536_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0536_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0536_handle_vs_node_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0536_solution_says_uchwyt():
    assert "UCHWYT" in (TASK.solution or "").upper()
