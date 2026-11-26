"""test_1878_dh_gole_liczby_bez_etykiet_nie_przechodza — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

DH = get_task("crypto-dh")


def test_dh_gole_liczby_bez_etykiet_nie_przechodza():
    assert _evaluate(DH, "8 19 2")[0] < 2 / 3

