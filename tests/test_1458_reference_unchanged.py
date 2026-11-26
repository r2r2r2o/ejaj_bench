"""test_1458_reference_unchanged — wyodrębnione z tests/test_shard08_false_positive_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key',['prog-http','basic-pierwiastek-h2o','basic-jednostki','mat-rzad','pl-antonimy','wiedza-h-przeliczniki'])
def test_reference_unchanged(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1

