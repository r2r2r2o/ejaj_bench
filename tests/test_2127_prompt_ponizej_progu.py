"""test_2127_prompt_ponizej_progu — wyodrębnione z tests/test_shard10_f0513_rune_not_grapheme.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-string-vs-rozmiar")


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3

