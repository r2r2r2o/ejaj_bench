"""test_1391_groupby_must_use_reduce_not_only_produce_matching_groups — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_groupby_must_use_reduce_not_only_produce_matching_groups():
    task=get_task('js-array-metody')
    code='''```js
export function groupBy(arr,key) {
  const out=Object.create(null);
  for (const el of arr) (out[el[key]] ??= []).push(el);
  return out;
}
```'''
    score,detail=_evaluate(task,code)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,'```js\n'+task.solution+'\n```')
    assert score==1,detail

