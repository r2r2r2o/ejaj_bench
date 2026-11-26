"""test_1393_groupby_cannot_add_unrequested_groups — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_groupby_cannot_add_unrequested_groups():
    task=get_task('js-array-metody')
    bad=task.solution.replace('return arr.reduce(', 'return arr.reduce(').replace('}, Object.create(null));', '}, {extra: []});')
    score,detail=_evaluate(task,'```js\n'+bad+'\n```')
    assert score < PASS_THRESHOLD, detail

