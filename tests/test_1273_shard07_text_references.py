"""test_1273_shard07_text_references — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['linux-xargs','linux-chmod','linux-procesy','linux-ps-stdout','js-closure','js-async-await','js-nullish','js-json-clone'])
def test_shard07_text_references(key):
    task=get_task(key)
    score, detail=_evaluate(task,task.solution)
    assert score==1, detail

