"""test_0996_numeric_rejection_change_is_measured_in_manifest — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import tasks_version

def test_numeric_rejection_change_is_measured_in_manifest():
    from localbench.quality import _evaluate
    task=get_task('basic-dodawanie')
    samples=tasks_version._probki_dla(task)
    assert 'numeric_rejected_answer' in samples
    assert _evaluate(task,samples['numeric_rejected_answer'])[0]==0
    assert _evaluate(task,samples['numeric_double_negation'])[0]==1

