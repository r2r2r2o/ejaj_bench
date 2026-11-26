"""test_1316_product_variance_requires_squared_means — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_product_variance_requires_squared_means():
    task=get_task('prob-v-wariancja-iloczynu')
    bad=task.solution.replace(')^2',')')
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

