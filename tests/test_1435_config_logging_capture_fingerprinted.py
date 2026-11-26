"""test_1435_config_logging_capture_fingerprinted — wyodrębnione z tests/test_shard08_code_manifest_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.tasks_version import sygnatura_zadania

def test_config_logging_capture_fingerprinted():
 t=get_task('clean-bledy')
 result=sygnatura_zadania(t,lambda *_:(0.,''),grader_behaviour=())
 assert 'shard08:rpc-root-logging-capture-v1' in result['behaviour']

