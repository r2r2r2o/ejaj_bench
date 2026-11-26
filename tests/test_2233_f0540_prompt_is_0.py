"""test_2233_f0540_prompt_is_0 — wyodrębnione z tests/test_shard10_f0540_opt_in.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-h-serializacja-typy")


def test_f0540_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0

