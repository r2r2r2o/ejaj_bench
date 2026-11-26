"""test_2203_f0532_solution_qualifies — wyodrębnione z tests/test_shard10_f0532_as_written.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-v-kolejnosc-inicjalizacji-pol")


def test_f0532_solution_qualifies():
    assert "JAK NAPISANO" in (TASK.solution or "").upper()

