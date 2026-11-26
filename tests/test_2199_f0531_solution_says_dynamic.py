"""test_2199_f0531_solution_says_dynamic — wyodrębnione z tests/test_shard10_f0531_slicing_dynamic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-h-obciecie-obiektu")


def test_f0531_solution_says_dynamic():
    assert "DYNAMICZNY" in (TASK.solution or "").upper()

