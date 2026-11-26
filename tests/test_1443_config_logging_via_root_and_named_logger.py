"""test_1443_config_logging_via_root_and_named_logger — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_config_logging_via_root_and_named_logger():
 t=get_task('clean-bledy')
 for replacement in ('logging.error("Błąd %s", path)',
                     'logging.getLogger("app.config").exception("Błąd %s", path)'):
  code=t.solution.replace('log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)',replacement)
  assert _evaluate(t,code)[0]==1

