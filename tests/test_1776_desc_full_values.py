"""test_1776_desc_full_values — wyodrębnione z tests/test_shard09_f0439_labeled_values.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer,exp', [
    ('średnia: 9, mediana: 7, dominanta: 7', 1.0),
    ('średnia: 9.0, mediana: 7, dominanta: 7', 1.0),
    ('średnia: 9, mediana: 70, dominanta: 70', 0.25),
    ('średnia: 9, mediana: 7, dominanta: 70', 0.5),
    ('średnia: 19, mediana: 7, dominanta: 7', 0.5),
])
def test_desc_full_values(answer, exp):
    assert _evaluate(get_task('stat-mediana'), answer)[0] == pytest.approx(exp)

