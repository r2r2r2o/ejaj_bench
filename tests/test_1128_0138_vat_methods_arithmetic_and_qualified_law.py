"""test_1128_0138_vat_methods_arithmetic_and_qualified_law — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0138_vat_methods_arithmetic_and_qualified_law():
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal('.01')
    line = (Decimal('.035') * Decimal('.23')).quantize(q, rounding=ROUND_HALF_UP) * 100
    total = (Decimal('.035') * 100 * Decimal('.23')).quantize(q, rounding=ROUND_HALF_UP)
    assert line - total == Decimal('.19')
    task = get_task('dane-h-zaokraglanie-na-sumie')
    assert 'nie oznacza automatycznie błędu prawnego' in task.solution
    assert _evaluate(task, task.solution)[0] == 1

