"""test_0456_lora_correct_passive_negation — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_lora_correct_passive_negation():
    t=get_task('llm-lora')
    assert _evaluate(t,t.solution+' Adaptery nie są zamrożone, bazowe wagi nie są trenowane.')[0]>=2/3

