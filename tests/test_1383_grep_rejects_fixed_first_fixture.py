"""test_1383_grep_rejects_fixed_first_fixture — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad', [
    ('linux-grep-c', "```bash\nprintf '3\\n' # ^ = początek linii\n```"),
    ('linux-grep-rygory', "printf 'one\\nbefore\\nERROR hit\\nafter\\ntwo\\n'"),
])
def test_grep_rejects_fixed_first_fixture(key,bad):
    task=get_task(key)
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

