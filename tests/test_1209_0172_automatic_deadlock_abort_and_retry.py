"""test_1209_0172_automatic_deadlock_abort_and_retry — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0172_automatic_deadlock_abort_and_retry():
    task = get_task('postgres-v-zakleszczenie-dwoch-transakcji')
    answer = ('To deadlock: A trzyma pierwszy wiersz i czeka na drugi, B odwrotnie. '
              'PostgreSQL sam wykrywa cykl i przerywa jedną transakcję, co rozwiązuje '
              'zakleszczenie; nie może pozwolić obu kontynuować bez zwolnienia zasobu. '
              'Aplikacja powinna ponowić całą wycofaną transakcję. Zapobieganie: '
              'deterministyczna, identyczna kolejność aktualizacji wierszy we wszystkich '
              'transakcjach i krótkie transakcje.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie może tego rozwiązać sama' not in task.prompt

