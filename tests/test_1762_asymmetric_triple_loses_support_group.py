"""test_1762_asymmetric_triple_loses_support_group — wyodrębnione z tests/test_shard09_f0436_scaled_support.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci'


def test_asymmetric_triple_loses_support_group():
    wrong = ('Kowariancja to brak liniowego. Weź X o wartościach -1, 0, 2 i Y=X²: cov wychodzi '
             'zero, zależność nieliniowa kwadratowa, niezależność nie wynika.')
    assert _evaluate(get_task(KEY), wrong)[0] < 1.0

