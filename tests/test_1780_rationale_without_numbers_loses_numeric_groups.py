"""test_1780_rationale_without_numbers_loses_numeric_groups — wyodrębnione z tests/test_shard09_f0440_salary_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

T1 = 'stat-pulapka-srednia-mediana'


def test_rationale_without_numbers_loses_numeric_groups():
    t = get_task(T1)
    assert _evaluate(t, 'mediana lepiej opisuje typową pensję, średnią zawyża outlier')[0] == 0.5

