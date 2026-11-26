"""test_1247_0171_rls_sql_order_matches_requested_sequence — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0171_rls_sql_order_matches_requested_sequence():
    task=get_task('pg-rls-statycznie')
    code=('CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'Bez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0

