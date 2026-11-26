"""test_1376_msbuild_unconditional_error_before_message_not_full_credit — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_unconditional_error_before_message_not_full_credit():
    task=get_task('msbuild-target')
    bad=task.solution.replace('<Message','<Error Text="fatal" /><Message')
    assert _evaluate(task,bad)[0] < PASS_THRESHOLD
    after=task.solution.replace('</Target>','<Error Text="fatal" /></Target>')
    # Również błąd po wiadomości psuje wynik całej kompilacji.
    assert _evaluate(task,after)[0] < PASS_THRESHOLD

