"""test_2207_f0533_solution_says_unspecified — wyodrębnione z tests/test_shard10_f0533_signature_qualified.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-u-move-i-kolejnosc-oceny")


def test_f0533_solution_says_unspecified():
    assert "UNSPECIFIED" in (TASK.solution or "").upper()

