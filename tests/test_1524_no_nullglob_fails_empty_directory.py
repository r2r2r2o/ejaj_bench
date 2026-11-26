"""test_1524_no_nullglob_fails_empty_directory — wyodrębnione z tests/test_shard08_logs_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_no_nullglob_fails_empty_directory():
 t=get_task('bash-logi-bledow');bad=t.solution.replace('shopt -s nullglob dotglob','shopt -s dotglob')
 assert _evaluate(t,bad)[0]<1

