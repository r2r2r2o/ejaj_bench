"""test_1157_0128_decimal_explicit_import_and_usage — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0128_decimal_explicit_import_and_usage():
    task = get_task('edge-float-sum')
    bad = "def sum_money(values):\n    return format(sum(map(float, values)), '.2f')"
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, '# Decimal\n' + bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    alias = "import decimal as dec\ndef sum_money(values):\n return str(sum((dec.Decimal(v) for v in values), dec.Decimal('0')).quantize(dec.Decimal('0.01')))"
    assert _evaluate(task, alias)[0] == 1
    from_alias = "from decimal import Decimal as D\ndef sum_money(values):\n return str(sum(map(D, values), D('0')).quantize(D('0.01')))"
    assert _evaluate(task, from_alias)[0] == 1

