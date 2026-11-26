"""test_1049_0013_median_window_prohibition — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0013_median_window_prohibition():
    task = get_task('u-top-sql-mediana')
    bad = ('SELECT AVG(wartosc) FROM (SELECT wartosc, ROW_NUMBER() OVER '
           '(ORDER BY wartosc) AS rn, COUNT(*) OVER () AS n FROM pomiar) '
           'WHERE rn IN ((n + 1) / 2, (n + 2) / 2)')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, '-- OVER percentile_cont\n' + task.solution)[0] == 1

