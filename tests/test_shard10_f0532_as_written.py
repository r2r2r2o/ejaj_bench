"""Regresja F0532: najpierw czytać KOD JAK NAPISANO.

Przy tej deklaracji kolejność jest poprawna; ostrzeżenie i losowość
dotyczą INNEJ klasy (wektor pierwszy).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-v-kolejnosc-inicjalizacji-pol")
NEG = (
    "Jak napisano: deklaracje i lista inicjalizacyjna zgadzają się (pojemnosc_ "
    "przed dane_), więc kolejność jest poprawna; ostrzeżenie nie dotyczy tego "
    "kodu. Losowy rozmiar musiałby pochodzić z innej klasy, gdzie kolejność "
    "w klasie i na liście inicjalizacyjnej się różnią — inicjalizacyjn ini "
    "zawsze po deklaracji."
)


def test_f0532_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0532_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0532_as_written_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0532_solution_qualifies():
    assert "JAK NAPISANO" in (TASK.solution or "").upper()
