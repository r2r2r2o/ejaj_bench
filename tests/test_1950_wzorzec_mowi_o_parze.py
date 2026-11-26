"""test_1950_wzorzec_mowi_o_parze — wyodrębnione z tests/test_shard10_f0473_fn_union_pair.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_wzorzec_mowi_o_parze():
    sol = (TASK.solution or "").lower()
    assert "par" in sol and "iloczyn" in sol

