"""test_1960_wzorzec_nie_zawiera_blednej_tezy — wyodrębnione z tests/test_shard10_f0475_brand_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-v-typ-znacznikowy")


def test_wzorzec_nie_zawiera_blednej_tezy():
    assert "ani do gołego napisu" not in (TASK.solution or "")

