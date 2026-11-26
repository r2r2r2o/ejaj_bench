"""test_2229_f0539_prompt_is_0 — wyodrębnione z tests/test_shard10_f0539_client_budget.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-pulapka-timeout")


def test_f0539_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

