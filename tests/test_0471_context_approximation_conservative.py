"""test_0471_context_approximation_conservative — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize("amount,acceptable",[(100,False),(500,False),(807,True)])
def test_context_approximation_conservative(amount,acceptable):
    answer=f"Przekroczony limit 9000 > 8192. Streszcz prompt o około {amount} tokenów albo użyj większego okna."
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is acceptable

