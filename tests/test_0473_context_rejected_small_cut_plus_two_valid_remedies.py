"""test_0473_context_rejected_small_cut_plus_two_valid_remedies — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 1 token, lecz skróć prompt o 808 tokenów albo użyj większego okna.',
 'Przekroczony limit 9000 > 8192. Skrócenie promptu o 1 token nie wystarczy, ale skróć prompt o 808 tokenów albo użyj większego okna.',
])
def test_context_rejected_small_cut_plus_two_valid_remedies(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3

