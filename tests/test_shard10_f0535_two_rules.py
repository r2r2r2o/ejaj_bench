"""Regresja F0535: DWIE odrębne reguły terminate.

(1) ucieczka z noexcept — także bez wcześniejszego wyjątku;
(2) drugi wyjątek w trakcie unwindingu.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-wyjatek-w-destruktorze")
NEG = (
    "Dwie reguły: ucieczka z noexcept (nie rzuca) kończy proces (terminate, "
    "zakończeniu) także bez wcześniejszego wyjątku; destruktor rzucający w "
    "trakcie odwracania stosu (unwinding, dwa wyjątki, drugi wyjątek, podwójn) "
    "też terminate. Poprawka: try/catch z połknięciem (połyk, złap) i jawny "
    "close/commit; sprzątanie noexcept."
)


def test_f0535_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0535_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0535_two_rules_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0535_solution_says_nawet_gdy():
    assert "NAWET GDY" in (TASK.solution or "").upper()
