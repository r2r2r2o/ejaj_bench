"""test_0983_pandas_reference_through_isolated_rpc — wyodrębnione z tests/test_main_executable_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['dane-pandas-grupowanie', 'dane-pandas-sprzedaz', 'dane-pandas-czyszczenie'])
def test_pandas_reference_through_isolated_rpc(key):
    task = get_task(key)
    assert task is not None and task.solution
    score, detail = _evaluate(task, task.solution)
    assert score == 1.0, detail

