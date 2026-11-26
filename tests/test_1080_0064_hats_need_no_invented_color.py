"""test_1080_0064_hats_need_no_invented_color — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0064_hats_need_no_invented_color():
    task = get_task('logika-u-wiedza-o-wiedzy')
    answer = ('Gdyby pierwszy widział dwa niebiałe kapelusze, wiedziałby od razu, że ma biały. '
              'Jego odpowiedź wyklucza tę parę. Gdyby trzeci miał niebiały kapelusz, '
              'drugi znałby już swój biały; skoro drugi nie wiedział, trzeci ma biały. '
              'To wspólna wiedza o wiedzy.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

