"""Regresja F0539: po stronie klienta liczy się OperationTimeout/SendTimeout.

Minuta to domyślna bindu (budżet), nie diagnoza wolnej warstwy.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-pulapka-timeout")
NEG = (
    "Po stronie klienta operację limituje OperationTimeout dziedziczony "
    "z SendTimeout bindingu (budżet na odpowiedź); ReceiveTimeout po stronie "
    "klienta nieużywany. Minuta to domyślna bindu, nie diagnoza warstwy — "
    "zwiększ SendTimeout w konfiguracji bindingu albo kodem."
)


def test_f0539_ref_is_1():
    assert _evaluate(TASK, TASK.expect or "")[0] == 1.0


def test_f0539_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0539_client_budget_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0539_layer_blame_capped():
    assert _evaluate(TASK, "Serwer jest wolny, trzeba zoptymalizować bazę.")[0] <= 0.5
