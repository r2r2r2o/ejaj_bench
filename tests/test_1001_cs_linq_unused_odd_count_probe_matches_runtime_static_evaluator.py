"""test_1001_cs_linq_unused_odd_count_probe_matches_runtime_static_evaluator — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import tasks_version

def test_cs_linq_unused_odd_count_probe_matches_runtime_static_evaluator():
    task=get_task('cs-linq')
    assert _evaluate(task,tasks_version._probki_dla(task)['unused_odd_count'])[0]==1

