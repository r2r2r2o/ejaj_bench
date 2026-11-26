"""test_0994_task_specific_grading_in_fingerprint — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench import tasks_version

def test_task_specific_grading_in_fingerprint():
    score=lambda *_:(0,'')
    common=('grader:test=0.0',)
    top=tasks_version.sygnatura_zadania(get_task('ds-topk-kod'),score,grader_behaviour=common)
    med=tasks_version.sygnatura_zadania(get_task('u-top-sql-mediana'),score,grader_behaviour=common)
    assert 'python:heapq-static-call-graph-v69-native-and-empty' in top['behaviour']
    assert 'sqlite:median-extra-even-duplicates-v1' in med['behaviour']

