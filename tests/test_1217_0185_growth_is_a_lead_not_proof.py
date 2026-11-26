"""test_1217_0185_growth_is_a_lead_not_proof — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0185_growth_is_a_lead_not_proof():
    import json
    from pathlib import Path
    task = get_task('windbg-u-heap-nie-usunieta')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    cache = [bytes(64) for _ in range(4)]
    assert sum(map(len, cache)) == 256
    cache.clear()
    assert not cache
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

