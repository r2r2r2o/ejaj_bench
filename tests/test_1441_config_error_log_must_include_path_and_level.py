"""test_1441_config_error_log_must_include_path_and_level — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('substitute',[
 'pass',
 'log.warning("failed %s",path)',
 'log.error("failed")',
 'log.error("failed %s", "different-path")',
])
def test_config_error_log_must_include_path_and_level(substitute):
 t=get_task('clean-bledy')
 old='log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)'
 code=t.solution.replace(old,substitute)
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1

