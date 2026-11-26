"""test_1267_bash_new_fixtures_accept_references — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['linux-bash-real-sum', 'linux-bash-real-rename', 'linux-bash-real-parse'])
def test_bash_new_fixtures_accept_references(key):
    task = get_task(key)
    score, detail = _evaluate(task, task.solution)
    assert score == 1, detail

