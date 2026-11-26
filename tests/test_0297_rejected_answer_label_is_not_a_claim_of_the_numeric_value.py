"""test_0297_rejected_answer_label_is_not_a_claim_of_the_numeric_value — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rejected_answer_label_is_not_a_claim_of_the_numeric_value():
    task=get_task('rozum-procenty')
    assert _evaluate(task,'Niepoprawna odpowiedź: 6. Wynik: 143.')[0] == 0
    assert _evaluate(task,'Odpowiedź: 6 uczniów.')[0] == 1
    assert _evaluate(task,'Niepoprawna odpowiedź: 143. Odpowiedź: 6 uczniów.')[0] == 1

