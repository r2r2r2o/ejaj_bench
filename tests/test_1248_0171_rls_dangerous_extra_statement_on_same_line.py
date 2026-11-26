"""test_1248_0171_rls_dangerous_extra_statement_on_same_line — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('extra',[
 'CREATE POLICY p2 ON dokumenty USING (true);',
 'ALTER POLICY p ON public."dokumenty" USING (true);',
])
def test_0171_rls_dangerous_extra_statement_on_same_line(extra):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user); '
          +extra+'\nBez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0

