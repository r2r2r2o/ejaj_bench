"""test_1749_rejected_equivalent_not_counted — wyodrębnione z tests/test_shard09_f0429_equivalent_fractions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer', [
    'Odpowiedź to nie 2/8',
    '2/8 to błędny wynik, poprawny to 1/3',
])
def test_rejected_equivalent_not_counted(answer):
    assert _evaluate(get_task('stat-rozklad-dwumianowy'), answer)[0] == 0.0

