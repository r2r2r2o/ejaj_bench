"""test_2211_f0534_solution_says_exception — wyodrębnione z tests/test_shard10_f0534_return_exception.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-h-referencja-do-obiektu-tymczasowego")


def test_f0534_solution_says_exception():
    assert "WYJĄTEK" in (TASK.solution or "").upper()

