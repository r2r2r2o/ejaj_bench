"""test_2221_f0537_prompt_capped — wyodrębnione z tests/test_shard10_f0537_distinct_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-kontrakt")


def test_f0537_prompt_capped():
    # Prompt wymienia nazwy atrybutów, ale nie pokazuje kodu: cap 0.5.
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5

