"""test_2231_f0539_layer_blame_capped — wyodrębnione z tests/test_shard10_f0539_client_budget.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-pulapka-timeout")


def test_f0539_layer_blame_capped():
    assert _evaluate(TASK, "Serwer jest wolny, trzeba zoptymalizować bazę.")[0] <= 0.5

