"""test_0469_context_explicit_reduction_boundary — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('amount,accepted',[(1,False),(500,False),(807,False),(808,True),(1000,True)])
def test_context_explicit_reduction_boundary(amount,accepted):
    answer=f'Przekroczenie limitu 9000 > 8192. Streszcz prompt o {amount} tokenów albo użyj większego okna.'
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is accepted

