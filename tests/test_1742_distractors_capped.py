"""test_1742_distractors_capped — wyodrębnione z tests/test_shard09_f0427_conditioning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'prawd-u-warunkowanie-na-niezajsciu'


B = 'prawd-u-warunkowanie-na-sumie'


DYSTR_A = ('Warunkowanie odwrotne: informacja o drugim zmienia pierwsze, a nie 3/5. Bez zwracania kolejność '
           'ma znaczenie, Bayes aktualizuje. Poprawna odpowiedź to 3/4, nie 1/2.')


DYSTR_B = ('Warunkowanie na sumie: pięć par daje 8, więc odpowiedź to 5/36 względem wszystkich 36 par. '
           'Para (3,5) jest jedna z pięciu, ale liczymy 5/36, nie 1/5.')


def test_distractors_capped():
    assert _evaluate(get_task(A), DYSTR_A)[0] == 0.5
    assert _evaluate(get_task(B), DYSTR_B)[0] == 0.5

