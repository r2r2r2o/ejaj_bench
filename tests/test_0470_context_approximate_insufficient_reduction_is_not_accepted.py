"""test_0470_context_approximate_insufficient_reduction_is_not_accepted — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_approximate_insufficient_reduction_is_not_accepted():
    answer='Przekroczony limit 9000 > 8192. Streszcz prompt o około 100 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

