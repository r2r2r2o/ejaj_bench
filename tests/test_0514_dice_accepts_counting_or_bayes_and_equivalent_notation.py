"""test_0514_dice_accepts_counting_or_bayes_and_equivalent_notation — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


DICE = 'prawd-u-warunkowanie-na-sumie'


@pytest.mark.parametrize('answer', [
    'Wśród wyników o sumie 8 jest 5 równoprawdopodobnych możliwości. Tylko (3,5) spełnia warunek. Wynik: 20%.',
    'Prawdopodobieństwo wspólne to 1/36, a prawdopodobieństwo sumy 8 to 5/36. '
    'Dzielę pierwsze przez drugie, bo znam sumę. Wynik: 0,2.',
    r'Istnieje 5 możliwych wyników z sumą 8, a tylko para (3, 5) ma trójkę na pierwszej kostce. P = \(\frac{1}{5}\).',
])
def test_dice_accepts_counting_or_bayes_and_equivalent_notation(answer):
    assert grade(DICE, answer) == 1.0

