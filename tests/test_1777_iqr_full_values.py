"""test_1777_iqr_full_values — wyodrębnione z tests/test_shard09_f0439_labeled_values.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer,exp', [
    ('Q1: 2,5, Q3: 6,5, IQR: 4', 1.0),
    ('Q1=2,5, Q3=6,5, IQR=4', 1.0),
    ('Q1: 2,5, Q3: 6,5, IQR: 4.', 1.0),
    ('Q1: 2,55, Q3: 6,55, IQR: 40', 0.0),
    ('Q1: 2,5, Q3: 6,55, IQR: 4', 2/3),
])
def test_iqr_full_values(answer, exp):
    assert _evaluate(get_task('stat-percentyl'), answer)[0] == pytest.approx(exp)

