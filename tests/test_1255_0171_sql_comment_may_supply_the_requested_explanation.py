"""test_1255_0171_sql_comment_may_supply_the_requested_explanation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('explanation',[
 '-- Bez polityki po włączeniu obowiązuje default deny dla zwykłych ról.',
 '/* Bez polityki po włączeniu obowiązuje default deny dla zwykłych ról. */',
])
def test_0171_sql_comment_may_supply_the_requested_explanation(explanation):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          +explanation)
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1

