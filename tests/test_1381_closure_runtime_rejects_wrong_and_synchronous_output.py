"""test_1381_closure_runtime_rejects_wrong_and_synchronous_output — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_closure_runtime_rejects_wrong_and_synchronous_output():
    task=get_task('js-closure')
    intro='3, 3, 3, ponieważ var to wspólna zmienna.\n```js\n'
    for code in ('for (let i=0;i<3;i++) setTimeout(() => console.log(99),0);',
                 'for (let i=0;i<3;i++) console.log(i);',
                 'for (let i=0;i<3;i++) setTimeout(() => console.log(3),0);'):
        score,detail=_evaluate(task,intro+code+'\n```')
        assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

