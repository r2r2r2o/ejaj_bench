"""test_1377_edge_zero_correct_code_with_wrong_explanation_is_capped — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_edge_zero_correct_code_with_wrong_explanation_is_capped():
    answer='0 jest falsy, ale 0 || 10 zwraca 0.\n```js\nfunction getCount(cfg){return cfg.count ?? 0;}\n```'
    assert _evaluate(get_task('edge-falsy-zero'),answer)[0] < PASS_THRESHOLD

