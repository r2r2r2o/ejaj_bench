"""test_1379_top_ip_numeric_reverse_separate_flags_are_allowed — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_top_ip_numeric_reverse_separate_flags_are_allowed():
    task=get_task('linux-potok')
    score,detail=_evaluate(task,task.solution.replace('sort -nr','sort -n -r'))
    assert score==1,detail

