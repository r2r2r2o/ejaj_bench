"""test_0532_variance_requires_the_condition_for_13_separately_from_the_extrema — wyodrębnione z tests/test_bielik_checkpoint_graders.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


def test_variance_requires_the_condition_for_13_separately_from_the_extrema():
    key = 'prob-v-wariancja-sumy-i-korelacja'
    formula = 'Var(X+Y) = 4 + 9 + 2·Cov(X,Y) = 13+12ρ. '
    tail = ('Przy korelacji −1 otrzymujemy 1, a przy +1 otrzymujemy 25, więc zakres to [1, 25]. '
            'Dywersyfikacja obniża ryzyko względem pełnej dodatniej korelacji dla ρ < 1.')
    assert grade(key, formula + 'Wynik 13 zachodzi tylko przy zerowej kowariancji. ' + tail) == 1.0
    assert grade(key, formula + 'Nie zawsze wynosi 13: przy kowariancji 0 wynosi 13. ' + tail) == 1.0
    wrong = formula + 'Student ma rację: wariancja sumy zawsze wynosi 13. ' + tail
    assert 0 < grade(key, wrong) < PASS_THRESHOLD
    wrong_range = formula + 'Przy kowariancji 0 wynik wynosi 13. Zakres to od 0 do 13. ' + tail
    assert grade(key, wrong_range) < 1.0

