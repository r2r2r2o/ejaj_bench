"""test_0472_context_denial_of_one_cut_does_not_exempt_a_second_bad_cut — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 1 token, ale skróć prompt o 2 tokeny albo użyj większego okna.',
 'Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów, albo skróć prompt o 1 token i użyj większego okna.',
])
def test_context_denial_of_one_cut_does_not_exempt_a_second_bad_cut(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

