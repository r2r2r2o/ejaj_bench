"""test_1260_shard05_cosine — wyodrębnione z tests/test_shard05_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_shard05_cosine():
    t = get_task('llm-embeddingi')
    bad = 'Embeddingi to wektory reprezentujące znaczenie tekstu; podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem (cosine jest niewrażliwe na skalę).'
    assert _evaluate(t, bad)[0] < 2/3
    assert _evaluate(t, bad + ' cos(a,b) = (a·b) / (||a||·||a||).')[0] < 2/3
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, bad + ' cos(a,b)=<a,b>/(||a||*||b||).')[0] == 1
    assert _evaluate(t, t.prompt)[0] < .5

