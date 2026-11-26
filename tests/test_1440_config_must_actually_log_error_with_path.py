"""test_1440_config_must_actually_log_error_with_path — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_config_must_actually_log_error_with_path():
 t=get_task('clean-bledy')
 code=t.solution.replace('log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)','pass')
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1

