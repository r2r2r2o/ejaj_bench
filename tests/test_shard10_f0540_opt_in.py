"""Regresja F0540: przy kontrakcie oznaczeniowym PRYWATNY członek też przechodzi.

Liczy się oznaczenie (opt-in), nie sama publiczność.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-h-serializacja-typy")
NEG = (
    "O przejściu decyduje kontrakt danych i serializacja: jawne oznaczenie "
    "(atrybut, DataMember, adnotacja, deklaracja) — prywatny członek z opt-in "
    "też się serializuje (prywatn, pole, właściwość). Bez oznaczenia: domyślne "
    "pominięcie (null, pominiety, ignorowan). Sprawdź konfigurację serializatora."
)


def test_f0540_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0540_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0540_opt_in_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0540_solution_qualifies():
    assert "OPT-IN" in (TASK.solution or "").upper().replace("OPTIN", "OPT-IN")
