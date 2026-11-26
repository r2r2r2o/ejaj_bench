"""test_1552_references — wyodrębnione z tests/test_shard08_pwsh_guard_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['pwsh-procesy','pwsh-pliki','pwsh-erroraction'])
def test_references(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

