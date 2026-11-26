"""test_0019_f0018_precision_and_original_cases — wyodrębnione z tests/test_audit_changed_prompts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from decimal import Decimal, ROUND_HALF_UP
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0018_precision_and_original_cases():
    exact=Decimal(10000)*Decimal('1.05')**3
    assert exact==Decimal('11576.250000')
    assert exact.quantize(Decimal('1'),rounding=ROUND_HALF_UP)==Decimal('11576')
    for key,bad,good in [('mat-procent-skladany','11577.25 zł','11576.25 zł'),('mat-procent-skladany-lata','Kwota: 11578 zł','Kwota: 11576 zł')]:
        task=get_task(key)
        assert _evaluate(task,bad)[0]<2/3
        assert _evaluate(task,good)[0]==1
        assert _evaluate(task,task.solution)[0]==1

