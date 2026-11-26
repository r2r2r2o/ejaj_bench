"""test_1290_redirect_direction_independent_of_other_points — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_redirect_direction_independent_of_other_points():
    task=get_task('linux-ps-stdout')
    bad=task.solution.replace('kieruje stderr tam, gdzie obecnie stdout', 'kieruje stdout do stderr')
    assert _evaluate(task,bad)[0]<1

