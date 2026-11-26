"""test_1113_0120_offline_merge_without_outbox — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0120_offline_merge_without_outbox():
    task = get_task('android-u-baza-offline-sync')
    answer = ('ETag i If-Match pozwalają odrzucić zapis nieaktualnej wersji. '
              'Klucz idempotencji UUID eliminuje duplikaty retry; konflikt rozwiąż przez '
              'three-way merge po polach albo decyzję użytkownika.')
    assert _evaluate(task, answer)[0] == 1

