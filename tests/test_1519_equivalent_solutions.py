"""test_1519_equivalent_solutions — wyodrębnione z tests/test_shard08_linear_system_fuzz_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer', ['x=3,0, y=1,0', 'x=+3.0, y=+1.0', 'x=3, y=1'])
def test_equivalent_solutions(answer):
 assert _evaluate(get_task('mat-uklad-macierzowy'),answer)[0]==1

