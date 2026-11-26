"""test_1874_rsa_zla_wartosc_czesciowo — wyodrębnione z tests/test_shard10_f0460_labeled_numbers.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest
from localbench.tasks import get_task

RSA = get_task("crypto-rsa-wykladniki")


def test_rsa_zla_wartosc_czesciowo():
    # Konwencja F0439: proporcjonalnie — 2/3 poprawnych to 2/3 (próg).
    assert _evaluate(RSA, "n = 3233, phi = 3120, d = 19")[0] == pytest.approx(2 / 3)

