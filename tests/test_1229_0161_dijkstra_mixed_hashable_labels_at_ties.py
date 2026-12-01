"""test_1229_0161_dijkstra_mixed_hashable_labels_at_ties — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0161_dijkstra_mixed_hashable_labels_at_ties():
    import json
    from fixture_paths import FIXTURES
    task = get_task('alg-dijkstra-kod')
    old = json.loads((FIXTURES / 'shard04_reference_cases.json').read_text())[task.key]
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```python\n' + old + '\n```')[0] == 0

