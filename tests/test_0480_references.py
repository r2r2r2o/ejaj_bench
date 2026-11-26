"""test_0480_references — wyodrębnione z tests/test_audit_replay_0206_0209.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['rx-email','rx-datetime','rx-slowa-palindrom','rx-ipv4','rx-pulapka-cena','rx-nazwane-grupy'])
def test_references(key):
    t=get_task(key)
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

