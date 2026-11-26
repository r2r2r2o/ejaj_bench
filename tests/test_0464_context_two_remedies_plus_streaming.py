"""test_0464_context_two_remedies_plus_streaming — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_context_two_remedies_plus_streaming():
    t=get_task('llm-kontekst-okno')
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt o 808 tokenów albo użyj większego okna. Streaming nie zwiększa okna.'
    assert _evaluate(t,answer)[0]>=2/3

