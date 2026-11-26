"""test_1778_reference_full_credit — wyodrębnione z tests/test_shard09_f0440_salary_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

T1 = 'stat-pulapka-srednia-mediana'


T2 = 'stat-h-srednia-a-mediana-dochnen'


@pytest.mark.parametrize('key', [T1, T2])
def test_reference_full_credit(key):
    t = get_task(key)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

