"""test_1766_zero_valid_paraphrase_full_credit — wyodrębnione z tests/test_shard09_f0437_zero_correlation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

ZERO = 'prob-zero-jedynka'


def test_zero_valid_paraphrase_full_credit():
    valid = ('W rozkładzie ciągłym singleton ma miarę zero, więc konkretna wartość ma '
             'prawdopodobieństwo 0, choć jest możliwa — zero prawdopodobieństwa to nie '
             'niemożliwość. Tylko zbiór pusty jest niemożliwy w sensie miary.')
    assert _evaluate(get_task(ZERO), valid)[0] == 1.0

