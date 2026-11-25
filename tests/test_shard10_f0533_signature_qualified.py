"""Regresja F0533: bez sygnatur f i typu a — unspecified, nie undefined.

Samo move to rvalue-cast; przeniesiony obiekt ważny, zwykle niegwarantowanie pusty.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-move-i-kolejnosc-oceny")
NEG = (
    "Bez sygnatur f i typu: samo std::move to tylko rzutowanie do rvalue "
    "(przenoszen), nie move. Kolejność oceny argumentów nieokreślona "
    "(unspecified), nie niezdefiniowana (undefined) — g(a) przed albo po. "
    "Przeniesiony obiekt standardowy jest ważny, ale zwykle nie gwarantowanie "
    "pusty. Poprawka: osobne wywołanie przed wywołaniem, nie dwa użycia w jedno "
    "wywołanie (sekwencji)."
)


def test_f0533_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0533_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0533_signature_qualified_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0533_solution_says_unspecified():
    assert "UNSPECIFIED" in (TASK.solution or "").upper()
