"""test_0468_llama3_reference_and_correction — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_llama3_reference_and_correction():
    t=get_task('llm-mit-apache')
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.solution+' Próg nie wynosi 100 mln.')[0]==1
    assert 'Meta Llama 3' in t.prompt and '2024' in t.prompt

