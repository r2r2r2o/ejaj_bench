"""test_1226_0175_ordinary_and_wraparound_autovacuum — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0175_ordinary_and_wraparound_autovacuum():
    import json
    from pathlib import Path
    task = get_task('postgres-h-autovacuum-blokada')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('ALTER TABLE wymagające ACCESS EXCLUSIVE czeka na konfliktującą blokadę. '
              'Sprawdź pg_blocking_pids(), pg_stat_activity i pg_locks; przyczyną może być '
              'długa transakcja lub ręczny VACUUM. Zwykły autovacuum jest automatycznie '
              'przerywany przy konflikcie; wariant chroniący przed wraparound nie jest. '
              'Ustaw lock_timeout i ponawiaj migrację poza szczytem, by ograniczyć kolejkę.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

