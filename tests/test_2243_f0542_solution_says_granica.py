"""test_2243_f0542_solution_says_granica — wyodrębnione z tests/test_shard10_f0542_scoped_queue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("wcf-v-kolejka-niezawodna")


def test_f0542_solution_says_granica():
    assert "GRANIC" in (TASK.solution or "").upper()

