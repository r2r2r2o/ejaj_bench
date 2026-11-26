"""test_1263_js_rejects_synthetic_bad_answers — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

@pytest.mark.skipif(not shutil.which('node'), reason='brak Node')
@pytest.mark.parametrize('key,answer', [
    ('js-array-metody', "export function groupBy(a,k){return {a:[{},{}],b:[{}]}}"),
    ('js-array-metody', "function groupBy(a,k){return a.reduce((x,e)=>((x[e[k]]??=[]).push(e),x),Object.create(null))}"),
    ('js-array-metody', "export function groupBy(a,k){return a.reduce((x,e)=>((x[e[k]]??=[]).push(e),x),{})}"),
    ('js-flatten', "export function flatten(a,d=1){return a.flat(d===2?1:d)}"),
    ('js-debounce', "export function debounce(fn,ms){let t;return (...a)=>{if(!t)t=setTimeout(()=>{t=null;fn(...a)},ms)}}"),
])
def test_js_rejects_synthetic_bad_answers(key, answer):
    score, detail = _evaluate(get_task(key), answer)
    assert score == 0.0, detail

