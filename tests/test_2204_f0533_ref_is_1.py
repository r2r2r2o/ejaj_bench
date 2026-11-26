"""test_2204_f0533_ref_is_1 — wyodrębnione z tests/test_shard10_f0533_signature_qualified.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-move-i-kolejnosc-oceny")


def test_f0533_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

