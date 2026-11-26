"""test_1262_js_reference — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

@pytest.mark.skipif(not shutil.which('node'), reason='brak Node')
@pytest.mark.parametrize('key', ['js-array-metody', 'js-flatten', 'js-debounce'])
def test_js_reference(key):
    task = get_task(key)
    score, detail = _evaluate(task, task.solution)
    assert score == 1.0, detail

