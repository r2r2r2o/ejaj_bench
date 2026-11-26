"""test_1754_correct_or_unlabeled_delegated — wyodrębnione z tests/test_shard09_f0433_swapped_labels.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
    ('prob-wartosc-oczekiwana', 'E = 3,5, Var = 2,9167'),
    ('prob-wartosc-oczekiwana', 'E(X) = 3,5, Var(X) = 35/12'),
    ('prob-niezalezne-zdarzenia', 'P(A∩B) = 0,2, P(A∪B) = 0,7'),
    ('stat-hard-5-mediana-parzysta', 'mediana 9, rozstęp 12'),
    ('prob-wartosc-oczekiwana', '3,5 oraz 2,9167'),
    ('prob-wartosc-oczekiwana', '2,9167 oraz 3,5'),
    ('stat-hard-5-mediana-parzysta', '9 oraz 12'),
    ('stat-hard-5-mediana-parzysta', '12 oraz 9'),
])
def test_correct_or_unlabeled_delegated(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 1.0

