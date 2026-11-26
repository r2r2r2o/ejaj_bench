"""test_0454_context_small_reduction_and_streaming_do_not_fit — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Streszcz prompt o jeden token, a streaming rozwiąże problem długości kontekstu.',
 'Przekroczony limit 9000 > 8192. Skróć prompt o jeden token, a streaming umożliwi obsłużenie 8999 tokenów.',
])
def test_context_small_reduction_and_streaming_do_not_fit(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

