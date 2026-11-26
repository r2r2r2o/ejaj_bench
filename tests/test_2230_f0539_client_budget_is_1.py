"""test_2230_f0539_client_budget_is_1 — wyodrębnione z tests/test_shard10_f0539_client_budget.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_f0539_client_budget_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

