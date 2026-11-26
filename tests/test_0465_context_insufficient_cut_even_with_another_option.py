"""test_0465_context_insufficient_cut_even_with_another_option — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_insufficient_cut_even_with_another_option():
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt o jeden token albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

