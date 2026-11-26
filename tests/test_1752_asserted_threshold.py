"""test_1752_asserted_threshold — wyodrębnione z tests/test_shard09_f0432_birthday_asserted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

KEY = 'prob-pulapka-urodziny'


@pytest.mark.parametrize('answer,exp', [
    ('Osób: 23, par jest 253 i przekracza połowę', 1.0),
    ('Wystarczą 23 osoby, bo par jest aż 253', 1.0),
    ('23 osoby wystarczą, par jest 253', 1.0),
    ('Osób: 23', 0.75),
    ('23 osoby nie wystarczą, potrzeba 30, bo par jest za mało do połowy', 0.0),
    ('Nie wystarczy 23 osoby, par jest za mało', 0.0),
    ('Osób: 30, a nie 23, choć par jest sporo', 0.0),
    ('Osób: 22, par jest 231', 0.0),
])
def test_asserted_threshold(answer, exp):
    assert _evaluate(get_task(KEY), answer)[0] == exp

