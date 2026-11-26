"""test_1218_0193_rounding_is_not_zero_padding — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0193_rounding_is_not_zero_padding():
    import json
    from decimal import Decimal, ROUND_HALF_UP
    from pathlib import Path
    task = get_task('instr-u-format-liczbowy')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert (Decimal(10) / 3).quantize(Decimal('.01'), rounding=ROUND_HALF_UP) == Decimal('3.33')
    assert Decimal('3.30') != Decimal('3.33')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

