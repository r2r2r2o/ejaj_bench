"""test_1367_edge_zero_runtime_accepts_equivalent_implementations — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('code',[
    'function getCount(cfg) { const v = cfg.count; return v ?? 0; }',
    'const getCount = cfg => cfg["count"] ?? 0;',
    'function getCount(cfg) { return (cfg.count) ?? 0; }',
])
def test_edge_zero_runtime_accepts_equivalent_implementations(code):
    answer='0 jest falsy, więc || zwraca 10.\n```js\n'+code+'\n```'
    score,detail=_evaluate(get_task('edge-falsy-zero'),answer)
    assert score==1,detail

