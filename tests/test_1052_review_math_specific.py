"""test_1052_review_math_specific — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,bad,good', [
    ('mat-srednia-wazona', 'Średnia: 43', 'Średnia: 4,30'),
    ('mat-ciag-geometryczny', 'q = 3, bo 6·q³ = 48 i q³ = 8.', 'q = 2'),
    ('mat-bitowe', '1) 450, 2) 1011010, 3) 2550', '1) 45, 2) 101101, 3) 255'),
    ('mat-uklad-rownan', 'x = 40, y = 30', 'x = 4, y = 3'),
    ('mat-prawd-rzut', 'P = 1/6 = 99%', 'P = 1/6 ≈ 16,7%'),
    ('mat-zaokraglanie', '2.68, bo liczba nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Użyj decimal.Decimal.',
     "2.67: binarny float jest nieco mniejszy od wartości dziesiętnej. Użyj Decimal('2.675').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)."),
])
def test_review_math_specific(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution or task.expect)[0] == 1

