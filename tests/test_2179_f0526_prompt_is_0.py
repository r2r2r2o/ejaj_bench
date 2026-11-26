"""test_2179_f0526_prompt_is_0 — wyodrębnione z tests/test_shard10_f0526_measure_context.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-u-context-transition")


def test_f0526_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

