"""test_1285_new_domain_rubrics_accept_references — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_new_domain_rubrics_accept_references():
    from localbench.tasks._internal.shard07_domain import RUBRICS
    for key in RUBRICS:
        task=get_task(key)
        score,detail=_evaluate(task,task.solution)
        assert score==1,(key,detail)

