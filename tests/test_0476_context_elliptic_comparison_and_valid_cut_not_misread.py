"""test_0476_context_elliptic_comparison_and_valid_cut_not_misread — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('tail',[
 'albo o 1 token więcej',
 'lub o 1 token mniej',
 'lub o 900 tokenów',
])
def test_context_elliptic_comparison_and_valid_cut_not_misread(tail):
    answer=f'Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów {tail} albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3

