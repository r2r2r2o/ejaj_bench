"""Regresja F0531: slicing — kopia MA typ dynamiczny Figura.

Dispatch idzie przez vtable kopii (poprawny polimorfizm na obciętym obiekcie);
dwa odrębne obiekty, dwa niszczenia.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-obciecie-obiektu")
NEG = (
    "Slicing: powstaje osobna kopia Figura (obcięcie, kopie części bazowej), "
    "której typ dynamiczny to Figura — dispatch idzie przez vtable kopii "
    "(polimorfizm po dynamicznym). Referencja/wskaźnik zachowuje Kwadrat. "
    "Destruktor: niszczona kopia (zniszcz bazy) i osobno oryginał."
)


def test_f0531_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0531_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0531_distinct_objects_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0531_solution_says_dynamic():
    assert "DYNAMICZNY" in (TASK.solution or "").upper()
