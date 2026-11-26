"""test_1511_reference_handles_additional_fixtures — wyodrębnione z tests/test_shard08_hosts_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from tools.validate_tasks import reference_answer

@pytest.mark.parametrize('fenced', [False, True])
def test_reference_handles_additional_fixtures(fenced):
    task = get_task('bash-przetwarzanie')
    assert task is not None
    answer = reference_answer(task) if fenced else task.solution
    assert answer
    score, detail = _evaluate(task, answer)
    assert score == 1, detail

