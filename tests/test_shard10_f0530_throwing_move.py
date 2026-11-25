"""Regresja F0530: move-only z rzucającym move nie daje silnej gwarancji.

move_if_noexcept wybierze MOVE, a porzucone źródło psuje rollback.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-gwarancja-wyjatkowa-kontenera")
NEG = (
    "Silna gwarancja (strong): rollback do poprzedniego stanu, nowy bufor "
    "tymczasowy i swap dopiero potem; sprzątanie destruktorami, bez wycieku. "
    "move_if_noexcept przy braku kopiowania wybiera przenoszenie nawet gdy move "
    "rzuca (noexcept fałsz) — wtedy częściowo zmodyfikowane źródło psuje "
    "rollback, więc trzeba słabszej obietnicy."
)


def test_f0530_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0530_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0530_throwing_move_only_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0530_basic_guarantee_mentioned():
    assert "PODSTAWOW" in (TASK.solution or "").upper()
