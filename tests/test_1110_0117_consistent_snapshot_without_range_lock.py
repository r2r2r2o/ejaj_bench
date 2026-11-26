"""test_1110_0117_consistent_snapshot_without_range_lock — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0117_consistent_snapshot_without_range_lock():
    task = get_task('java-u-poziom-izolacji')
    answer = ('W PostgreSQL READ COMMITTED daje migawkę każdej instrukcji. '
              'W jednej transakcji REPEATABLE READ zapewnia spójny snapshot raportu. '
              'Długa transakcja ma koszt dla współbieżności i czasem wymaga retry.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

