"""test_0383_backtracking_reversed_advice_does_not_pass — wyodrębnione z tests/test_audit_regex_anchors.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_backtracking_reversed_advice_does_not_pass():
    task=get_task('rx-h-katastrofalny-backtracking')
    bad='Zagnieżdżone kwantyfikatory powodują wykładniczy backtracking. Nie usuwaj zagnieżdżenia; RE2 nie pomaga.'
    assert _evaluate(task,bad)[0]<2/3

