"""test_1317_product_variance_square_with_bracket_notation — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_product_variance_square_with_bracket_notation():
    answer='Var(XY)=36+4*E[Y]**2+9*E[X]**2. Same wariancje nie wyznaczają wyniku; dla średnich równych zero daje 36.'
    score,detail=_evaluate(get_task('prob-v-wariancja-iloczynu'),answer)
    assert score==1,detail

