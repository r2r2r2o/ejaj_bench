"""test_2195_f0530_basic_guarantee_mentioned — wyodrębnione z tests/test_shard10_f0530_throwing_move.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-u-gwarancja-wyjatkowa-kontenera")


def test_f0530_basic_guarantee_mentioned():
    assert "PODSTAWOW" in (TASK.solution or "").upper()

