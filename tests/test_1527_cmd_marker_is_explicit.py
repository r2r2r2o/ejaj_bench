"""test_1527_cmd_marker_is_explicit — wyodrębnione z tests/test_shard08_manifest_exec.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.tasks_version import sygnatura_zadania

def test_cmd_marker_is_explicit():
 t=get_task('cmd-zmienne')
 result=sygnatura_zadania(t,lambda *_:(0.,''))
 assert 'shard08:cmd-static-control-order-v1' in result['behaviour']

