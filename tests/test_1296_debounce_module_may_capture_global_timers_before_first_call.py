"""test_1296_debounce_module_may_capture_global_timers_before_first_call — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_debounce_module_may_capture_global_timers_before_first_call():
    answer='const st=globalThis.setTimeout, ct=globalThis.clearTimeout; export function debounce(fn,ms){let t;return (...args)=>{ct(t);t=st(()=>fn(...args),ms)}}'
    score,detail=_evaluate(get_task('js-debounce'),answer)
    assert score==1,detail

