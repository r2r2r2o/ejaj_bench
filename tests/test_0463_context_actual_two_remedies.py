"""test_0463_context_actual_two_remedies — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_actual_two_remedies():
    t=get_task('llm-kontekst-okno')
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt co najmniej o 808 tokenów lub użyj większego okna kontekstu.'
    assert _evaluate(t,answer)[0]==1

