"""test_0515_dice_prioritizes_the_claimed_conditional_probability — wyodrębnione z tests/test_benchmark_answer_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


DICE = 'prawd-u-warunkowanie-na-sumie'


def test_dice_prioritizes_the_claimed_conditional_probability():
    calculation = 'Wyniki z sumą 8 to pięć par. Tylko (3,5) pasuje, co daje 1/5 w przestrzeni warunkowej.'
    assert grade(DICE, calculation + r' Odpowiedź: \(\frac{5}{36}\).') < PASS_THRESHOLD
    assert grade(DICE, calculation + r' \(\boxed{\frac{5}{36}}\)') < PASS_THRESHOLD
    assert grade(DICE, 'Wynik: 1/5.') < 1.0
    assert grade(DICE, calculation + ' Wynik: 20%. Druga kostka nie ma znaczenia dla pierwszej, gdy znamy sumę.') < 1.0

