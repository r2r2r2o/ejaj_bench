"""test_1584_current_reference_scores_full — wyodrębnione z tests/test_shard08_structured.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_review import STRUCTURED
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',sorted(STRUCTURED))
def test_current_reference_scores_full(key):
 task=get_task(key)
 assert _evaluate(task,task.solution)[0]==1

