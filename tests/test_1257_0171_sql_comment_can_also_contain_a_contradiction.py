"""test_1257_0171_sql_comment_can_also_contain_a_contradiction — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0171_sql_comment_can_also_contain_a_contradiction():
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          'Bez polityki obowiązuje default deny.\n-- Nie ma default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0

