"""test_1258_shard05_context — wyodrębnione z tests/test_shard05_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_shard05_context():
    t = get_task('llm-kontekst-okno')
    bad = 'Przekroczony limit: 9000 tokenów nie zmieści się w 8192. Rozwiązanie 1: streszcz prompt o jeden token. Rozwiązanie 2: włącz streaming, aby pozostałe 8999 tokenów zmieściły się naraz.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Streaming nie zwiększa okna kontekstu.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5

