"""test_2068_prompt_stanowi_politke_rownosci — wyodrębnione z tests/test_shard10_f0498_equals_age.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cs-equals")


def test_prompt_stanowi_politke_rownosci():
    assert "OBA pola" in (TASK.prompt or "") and "Age" in (TASK.prompt or "")

