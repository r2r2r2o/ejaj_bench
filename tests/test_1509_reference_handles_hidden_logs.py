"""test_1509_reference_handles_hidden_logs — wyodrębnione z tests/test_shard08_hidden_logs_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['bash-logi-bledow','bash-bezpieczny-skrypt'])
def test_reference_handles_hidden_logs(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

