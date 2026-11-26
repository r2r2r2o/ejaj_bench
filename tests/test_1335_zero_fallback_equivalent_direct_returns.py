"""test_1335_zero_fallback_equivalent_direct_returns — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('expr', ['cfg.count ?? 0', 'cfg["count"] ?? 0', "cfg['count'] ?? 0", 'cfg?.count ?? 0', '(cfg.count) ?? 0'])
def test_zero_fallback_equivalent_direct_returns(expr):
    answer='0 jest falsy i || daje 10.\n```js\nfunction getCount(cfg){ return '+expr+'; }\n```'
    assert score('edge-falsy-zero',answer)==1

