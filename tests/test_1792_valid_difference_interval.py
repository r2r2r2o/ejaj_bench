"""test_1792_valid_difference_interval — wyodrębnione z tests/test_shard09_f0443_ab_difference.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-test-ab'


VALID = ('Różnica B−A to 0,5 p.p. z SE ≈ 1,36 p.p. przy niezależnych grupach, więc 95% '
         'przedział dla różnicy obejmuje zero — brak istotnej przewagi. Liczy się '
         'bezpośredni test dwóch proporcji, nie nakładanie przedziałów brzegowych.')


def test_valid_difference_interval():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

