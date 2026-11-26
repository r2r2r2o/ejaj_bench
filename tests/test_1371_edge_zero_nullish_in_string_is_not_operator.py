"""test_1371_edge_zero_nullish_in_string_is_not_operator — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_edge_zero_nullish_in_string_is_not_operator():
    answer='0 jest falsy, || zwraca 10.\n```js\nconst dummy="??"; function getCount(cfg) { return cfg.count == null ? 0 : cfg.count; }\n```'
    assert _evaluate(get_task('edge-falsy-zero'),answer)[0] < PASS_THRESHOLD

