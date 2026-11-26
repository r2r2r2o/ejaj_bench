"""test_1229_0161_dijkstra_mixed_hashable_labels_at_ties — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0161_dijkstra_mixed_hashable_labels_at_ties():
    import json
    from pathlib import Path
    task = get_task('alg-dijkstra-kod')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```python\n' + old + '\n```')[0] == 0

