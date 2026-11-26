"""test_1781_thousand_notations — wyodrębnione z tests/test_shard09_f0440_salary_binding.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

T2 = 'stat-h-srednia-a-mediana-dochnen'


@pytest.mark.parametrize('answer,exp', [
    ('Średnia 4,0 tys., mediana 7,6 tys., po posortowaniu wartość środkowa, odporna na skrajne', 0.0),
    ('Średnia 7,6 tys., mediana 4,0 tys., po posortowaniu wartość środkowa, odporna na skrajne', 1.0),
    ('Średnia 7 600, mediana 4 000, po posortowaniu wartość środkowa, odporna na skrajne', 1.0),
])
def test_thousand_notations(answer, exp):
    assert _evaluate(get_task(T2), answer)[0] == exp

