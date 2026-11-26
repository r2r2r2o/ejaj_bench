"""test_2001_wzorzec_mowi_o_ciaglosci — wyodrębnione z tests/test_shard10_f0484_safe_range.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("json-v-duze-liczby")


def test_wzorzec_mowi_o_ciaglosci():
    assert "ciągło" in (TASK.solution or "").lower()

