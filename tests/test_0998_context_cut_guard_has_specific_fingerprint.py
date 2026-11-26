"""test_0998_context_cut_guard_has_specific_fingerprint — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench import tasks_version

def test_context_cut_guard_has_specific_fingerprint():
    task=get_task('llm-kontekst-okno')
    sig=tasks_version.sygnatura_zadania(task,lambda *_:(0,''),grader_behaviour=('grader:test=0.0',))
    assert 'context:comparative-small-reduction-v6' in sig['behaviour']

