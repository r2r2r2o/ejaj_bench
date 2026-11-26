"""test_1875_dh_wzorzec_przechodzi — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

DH = get_task("crypto-dh")


def test_dh_wzorzec_przechodzi():
    assert _evaluate(DH, DH.solution or "")[0] == 1.0

