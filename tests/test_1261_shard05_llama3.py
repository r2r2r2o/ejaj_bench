"""test_1261_shard05_llama3 — wyodrębnione z tests/test_shard05_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_shard05_llama3():
    t = get_task('llm-mit-apache')
    bad = 'Apache 2.0 jest permisywna i zawiera grant patentowy; Llama Community License wymaga osobnej umowy z Meta po przekroczeniu 100 mln aktywnych użytkowników miesięcznie oraz wymaga oznaczenia produktu i ogranicza używanie nazwy.'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, t.solution + ' Próg nie wynosi 100 mln.')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5

