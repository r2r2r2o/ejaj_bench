"""test_0474_context_denied_unspecified_cut_does_not_mask_second_concrete_cut — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_denied_unspecified_cut_does_not_mask_second_concrete_cut():
    answer='Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt, lecz skróć prompt o 2 tokeny albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

