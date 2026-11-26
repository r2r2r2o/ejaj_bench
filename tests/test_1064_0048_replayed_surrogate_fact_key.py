"""test_1064_0048_replayed_surrogate_fact_key — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0048_replayed_surrogate_fact_key():
    task = get_task('hurtownia-h-duplikat-a-klucz')
    answer = ('Tabela ma unikalne techniczne ID generowane od nowa podczas każdego uruchomienia. '
              'Dwa wiersze o ID 1 i 2 mogą zawierać to samo zdarzenie, więc unikalność ID '
              'nie zapewnia unikalności zdarzenia. Potrzebny jest stabilny klucz biznesowy '
              'i ograniczenie UNIQUE na nim oraz idempotentny MERGE zamiast kolejnych INSERT.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5

