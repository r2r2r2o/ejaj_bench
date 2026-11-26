"""test_1520_wrong_or_conflicting_assignments_not_full — wyodrębnione z tests/test_shard08_linear_system_fuzz_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer', ['x=3,32, y=1','x=3, y=1; x=4','x=3, y=1; y=2'])
def test_wrong_or_conflicting_assignments_not_full(answer):
 assert _evaluate(get_task('mat-uklad-macierzowy'),answer)[0]<1

