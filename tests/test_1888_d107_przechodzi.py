"""test_1888_d107_przechodzi — wyodrębnione z tests/test_shard10_f0462_any_inverse.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-mod-odwrotnosc")


def test_d107_przechodzi():
    assert (3 * 107) % 40 == 1  # świadek
    assert _evaluate(TASK, "d = 107")[0] == 1.0

