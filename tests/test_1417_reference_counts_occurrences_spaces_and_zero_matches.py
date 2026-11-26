"""test_1417_reference_counts_occurrences_spaces_and_zero_matches — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_reference_counts_occurrences_spaces_and_zero_matches():
 task=get_task('bash-logi-bledow')
 assert getattr(task.evaluator,'requires_exec',False)
 assert _evaluate(task,task.solution)[0]==1

