"""test_1093_0084_singleton_synchronized_access_or_lazy — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0084_singleton_synchronized_access_or_lazy():
    task = get_task('wzorce-h-singleton-a-watki')
    for answer in ('Wyścig dwóch wątków między sprawdzeniem null a inicjalizacją daje dwie instancje. Cały odczyt i utworzenie chronię tą samą blokadą lock na prywatnym statycznym obiekcie.',
                   'Wyścig przy sprawdzeniu i utworzeniu rozwiązuje Lazy<T> z trybem ExecutionAndPublication.'):
        assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.solution)[0] == 1

