"""test_1398_xargs_reference_still_passes — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_xargs_reference_still_passes():
    task=get_task('linux-xargs')
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

