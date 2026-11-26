"""test_1392_groupby_reduce_alias_captured_during_import_is_observed — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_groupby_reduce_alias_captured_during_import_is_observed():
    code='''```js
const reduce = Array.prototype.reduce;
export function groupBy(arr,key) {
  return reduce.call(arr,(out,el)=>{(out[el[key]] ??= []).push(el); return out;},Object.create(null));
}
```'''
    score,detail=_evaluate(get_task('js-array-metody'),code)
    assert score==1,detail

