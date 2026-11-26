"""test_1089_0079_managed_disk_grs_not_assumed — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0079_managed_disk_grs_not_assumed():
    task = get_task('azure-h-replikacja-a-odczyt-po-przelaczeniu')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie tryb grs' in task.solution.lower()
    assert 'lrs' in task.solution.lower() and 'zrs' in task.solution.lower()

