"""test_0457_one_lora_reversal_is_sufficient — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('sentence',[
 'Adaptery są zamrożone, bazowe wagi nie są trenowane.',
 'Zamrożone są adaptery.',
 'Bazowe wagi są trenowane.',
])
def test_one_lora_reversal_is_sufficient(sentence):
    t=get_task('llm-lora')
    assert _evaluate(t,t.solution+' '+sentence)[0]<2/3

