"""test_1873_rsa_permutacja_etykiet_nie_przechodzi — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

RSA = get_task("crypto-rsa-wykladniki")


def test_rsa_permutacja_etykiet_nie_przechodzi():
    assert _evaluate(RSA, "n = 3120, phi = 3233, d = 2753")[0] < 2 / 3

