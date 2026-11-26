"""test_1366_edge_zero_guard_runtime_rejects_dead_good_return — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_edge_zero_guard_runtime_rejects_dead_good_return():
    answer='0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg) { if (false) return cfg.count ?? 0; return cfg.count || 10; }\n```'
    assert _evaluate(get_task('edge-falsy-zero'),answer)[0] < PASS_THRESHOLD

