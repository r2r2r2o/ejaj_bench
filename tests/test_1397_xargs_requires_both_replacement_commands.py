"""test_1397_xargs_requires_both_replacement_commands — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer', [
 'Nazwy ze spacjami są niebezpieczne. find . -name "*.txt" -exec rm {} +',
 'Nazwy ze spacjami są niebezpieczne. find . -name "*.log" -printf x | wc -c',
])
def test_xargs_requires_both_replacement_commands(answer):
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score < PASS_THRESHOLD, detail

