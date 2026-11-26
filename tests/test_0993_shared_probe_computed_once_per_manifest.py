"""test_0993_shared_probe_computed_once_per_manifest — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import localbench.tasks as tasks
from localbench.tasks import get_task
from localbench import tasks_version

def test_shared_probe_computed_once_per_manifest(monkeypatch):
    subset=[get_task('kod-fizzbuzz'),get_task('ds-bst-kod'),get_task('ds-topk-kod'),get_task('u-top-sql-mediana')]
    calls=[]
    monkeypatch.setattr(tasks,'get_tasks',lambda:subset)
    monkeypatch.setattr(tasks_version,'_zachowanie_gradera',lambda: calls.append('probe') or ('grader:test=0.0',))
    first=tasks_version.compute_manifest()
    assert calls==['probe']
    assert first['task_count']==4
    tasks_version.compute_manifest()
    assert calls==['probe','probe']

