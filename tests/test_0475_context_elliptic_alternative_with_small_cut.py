"""test_0475_context_elliptic_alternative_with_small_cut — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_elliptic_alternative_with_small_cut():
    answer='Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów lub o 1 token i użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

