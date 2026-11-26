"""test_1277_probability_references — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['prob-u-oczekiwanie-warunkowe','prob-v-korelacja-trzech-zmiennych','prob-v-wariancja-iloczynu'])
def test_probability_references(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

