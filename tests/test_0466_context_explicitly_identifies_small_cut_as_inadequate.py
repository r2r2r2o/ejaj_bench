"""test_0466_context_explicitly_identifies_small_cut_as_inadequate — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_explicitly_identifies_small_cut_as_inadequate():
    answer='Przekroczenie limitu 9000 > 8192. Nie wystarczy skrócić prompt o jeden token. Streszcz prompt o 808 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3

