"""test_0414_rounding_half_up_may_be_mentioned_after_result — wyodrębnione z tests/test_audit_replay_0024_0103.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rounding_half_up_may_be_mentioned_after_result():
 t=get_task('mat-zaokraglanie')
 assert _evaluate(t,'Wynik to 2.67, ponieważ float jest binarny. Decimal z ROUND_HALF_UP daje 2.68.')[0]==1

