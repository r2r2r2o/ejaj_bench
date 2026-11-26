"""test_1747_equivalent_fraction_accepted — wyodrębnione z tests/test_shard09_f0429_equivalent_fractions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

EQUIV = [
    ('stat-rozklad-dwumianowy', '2/8'),
    ('prob-kostka-suma', '2/12'),
    ('prob-sum-2-kostki', '10/72'),
    ('prob-karty-as', '198/1326'),
    ('prob-bayes-choroba', '99/594'),
    ('prob-bez-zwracania', '20/56'),
]


@pytest.mark.parametrize('key,equiv', EQUIV)
def test_equivalent_fraction_accepted(key, equiv):
    assert _evaluate(get_task(key), f'Odpowiedź: {equiv}')[0] == 1.0

