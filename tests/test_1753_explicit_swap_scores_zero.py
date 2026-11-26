"""test_1753_explicit_swap_scores_zero — wyodrębnione z tests/test_shard09_f0433_swapped_labels.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
    ('prob-wartosc-oczekiwana', 'E = 2,9167, Var = 3,5'),
    ('prob-wartosc-oczekiwana', 'E(X) = 35/12, Var(X) = 3,5'),
    ('prob-wartosc-oczekiwana', 'Wartość oczekiwana wynosi 2,92, wariancja 3,5'),
    ('prob-niezalezne-zdarzenia', 'P(A∩B) = 0,7, P(A∪B) = 0,2'),
    ('stat-hard-5-mediana-parzysta', 'mediana 12, rozstęp 9'),
])
def test_explicit_swap_scores_zero(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 0.0

