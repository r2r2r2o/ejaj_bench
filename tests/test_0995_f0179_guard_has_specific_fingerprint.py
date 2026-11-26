"""test_0995_f0179_guard_has_specific_fingerprint — wyodrębnione z tests/test_manifest_probe_cache_targeted.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench import tasks_version

def test_f0179_guard_has_specific_fingerprint():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    sig=tasks_version.sygnatura_zadania(task,lambda *_:(0,''),grader_behaviour=('grader:test=0.0',))
    assert 'relation:explicit-arbitrary-composition-claim-v2' in sig['behaviour']

