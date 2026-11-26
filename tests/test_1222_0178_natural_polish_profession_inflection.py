"""test_1222_0178_natural_polish_profession_inflection — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0178_natural_polish_profession_inflection():
    from itertools import permutations
    task = get_task('wniosk-h-sprzecznosc-warunkow')
    possibilities = [(a, b, c) for a, b, c in permutations(('lekarz', 'prawnik', 'inżynier'))
                     if a != 'prawnik' and c not in ('lekarz', 'prawnik')]
    assert possibilities == [('lekarz', 'prawnik', 'inżynier')]
    answer = ('Jedynym zawodem dostępnym Cezaremu jest inżynier, gdyż obie pozostałe '
              'możliwości są wykluczone. Ponieważ ten zawód jest zajęty, dla Adama pozostaje '
              'lekarz, a dla Borysa prawnik; Adam nie może być prawnikiem, więc ten przydział '
              'jest wymuszony.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Adam — prawnik, Borys — lekarz, Cezary — inżynier. Wykluczenie.')[0] < 2/3

