"""test_2215_f0535_solution_says_nawet_gdy — wyodrębnione z tests/test_shard10_f0535_two_rules.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cpp-u-wyjatek-w-destruktorze")


def test_f0535_solution_says_nawet_gdy():
    assert "NAWET GDY" in (TASK.solution or "").upper()

