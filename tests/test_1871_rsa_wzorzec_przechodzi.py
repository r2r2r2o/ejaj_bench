"""test_1871_rsa_wzorzec_przechodzi — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

RSA = get_task("crypto-rsa-wykladniki")


def test_rsa_wzorzec_przechodzi():
    assert _evaluate(RSA, RSA.solution or "")[0] == 1.0

