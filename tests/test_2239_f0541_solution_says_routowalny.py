"""test_2239_f0541_solution_says_routowalny — wyodrębnione z tests/test_shard10_f0541_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("wcf-v-binding-dobor")


def test_f0541_solution_says_routowalny():
    assert "ROUTOWALNY" in (TASK.solution or "").upper()

