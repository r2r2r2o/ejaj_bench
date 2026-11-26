"""test_1386_references_survive_new_guards — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['prob-u-oczekiwanie-warunkowe','prob-v-korelacja-trzech-zmiennych','prob-v-wariancja-iloczynu','aws-cli-s3','aws-cli-cloudwatch','js-async-await','js-nullish'])
def test_references_survive_new_guards(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

