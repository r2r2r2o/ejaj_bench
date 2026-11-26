"""test_1755_partial_still_zero — wyodrębnione z tests/test_shard09_f0433_swapped_labels.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
    ('stat-hard-5-mediana-parzysta', 'mediana 9'),
    ('stat-hard-5-mediana-parzysta', 'lorem ipsum 9'),
])
def test_partial_still_zero(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 0.0

