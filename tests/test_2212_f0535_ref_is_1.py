"""test_2212_f0535_ref_is_1 — wyodrębnione z tests/test_shard10_f0535_two_rules.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-wyjatek-w-destruktorze")


def test_f0535_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

