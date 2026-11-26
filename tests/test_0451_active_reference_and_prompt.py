"""test_0451_active_reference_and_prompt — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['llm-kontekst-okno','llm-lora','tool-u-tar-przyrostowy','tool-u-pipefail-kod-wyjscia'])
def test_active_reference_and_prompt(key):
    t=get_task(key)
    assert _evaluate(t,t.solution)[0]>=2/3
    assert _evaluate(t,t.prompt)[0]<2/3

