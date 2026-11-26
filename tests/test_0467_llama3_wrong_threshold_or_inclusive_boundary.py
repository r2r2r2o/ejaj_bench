"""test_0467_llama3_wrong_threshold_or_inclusive_boundary — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('claim',[
 'Llama wymaga osobnej umowy po przekroczeniu 100 mln użytkowników.',
 'Llama wymaga licencji dla co najmniej 700 mln użytkowników.',
])
def test_llama3_wrong_threshold_or_inclusive_boundary(claim):
    t=get_task('llm-mit-apache')
    assert _evaluate(t,t.solution+' '+claim)[0]<2/3

