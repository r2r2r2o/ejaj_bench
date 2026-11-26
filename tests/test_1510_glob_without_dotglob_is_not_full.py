"""test_1510_glob_without_dotglob_is_not_full — wyodrębnione z tests/test_shard08_hidden_logs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['bash-logi-bledow','bash-bezpieczny-skrypt'])
def test_glob_without_dotglob_is_not_full(key):
 t=get_task(key);bad=t.solution.replace('nullglob dotglob','nullglob')
 assert _evaluate(t,bad)[0]<1

