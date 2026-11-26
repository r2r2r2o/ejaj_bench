"""test_1779_swapped_statistics_zero — wyodrębnione z tests/test_shard09_f0440_salary_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

T1 = 'stat-pulapka-srednia-mediana'


T2 = 'stat-h-srednia-a-mediana-dochnen'


def _swap_numbers(text):
    return text.replace('7600', 'TMP').replace('4000', '7600').replace('TMP', '4000')


@pytest.mark.parametrize('key', [T1, T2])
def test_swapped_statistics_zero(key):
    t = get_task(key)
    assert _evaluate(t, _swap_numbers(t.solution or t.expect or ''))[0] == 0.0

