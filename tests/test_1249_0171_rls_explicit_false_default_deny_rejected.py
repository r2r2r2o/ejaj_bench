"""test_1249_0171_rls_explicit_false_default_deny_rejected — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('explanation',[
 'Bez polityki nie obowiązuje default deny; wszyscy widzą wszystkie wiersze.',
 'Nie ma default deny. Wszyscy widzą dane.',
 'Default deny jest błędne: bez polityki wszyscy widzą dane.',
 'Default deny nie obowiązuje.',
 'Brak default deny.',
])
def test_0171_rls_explicit_false_default_deny_rejected(explanation):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'+explanation)
    assert _evaluate(task,code)[0]==0

