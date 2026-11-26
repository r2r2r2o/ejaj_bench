"""test_0997_f0017_rejected_form_is_in_fingerprint_probe_set — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench import tasks_version

def test_f0017_rejected_form_is_in_fingerprint_probe_set():
    from localbench.quality import _evaluate
    task=get_task('rozum-procenty')
    samples=tasks_version._probki_dla(task)
    # The first number of the solution is its asserted result, 6.
    assert _evaluate(task,samples['numeric_rejected_label'])[0]==0
    assert _evaluate(task,samples['numeric_rejected_bare_verb'])[0]==0

