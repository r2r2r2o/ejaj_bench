"""test_0477_context_negated_elliptic_cuts_are_not_recommended — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_negated_elliptic_cuts_are_not_recommended():
    answer='Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 100 tokenów lub o 1 token. Skróć prompt o 808 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3

