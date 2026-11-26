"""test_2219_f0536_solution_says_uchwyt — wyodrębnione z tests/test_shard10_f0536_handle_vs_node.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-u-shared-ptr-cycle")


def test_f0536_solution_says_uchwyt():
    assert "UCHWYT" in (TASK.solution or "").upper()

