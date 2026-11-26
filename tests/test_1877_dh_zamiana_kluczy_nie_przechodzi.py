"""test_1877_dh_zamiana_kluczy_nie_przechodzi — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

DH = get_task("crypto-dh")


def test_dh_zamiana_kluczy_nie_przechodzi():
    assert _evaluate(DH, "A = 19, B = 8, K = 2")[0] < 2 / 3

