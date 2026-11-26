"""test_2225_f0538_prompt_capped — wyodrębnione z tests/test_shard10_f0538_no_ranking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-bindingi")


def test_f0538_prompt_capped():
    # Prompt wymienia 3 nazwy (3/7), ale zero cech: < 2/3.
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5

