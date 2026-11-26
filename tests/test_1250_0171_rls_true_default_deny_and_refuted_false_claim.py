"""test_1250_0171_rls_true_default_deny_and_refuted_false_claim — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('explanation',[
 'Bez polityki obowiązuje default deny dla zwykłych użytkowników.',
 'Bez polityki nikt nie widzi wierszy; właściciel i superuser zwykle omijają RLS.',
 'Nieprawda, że nie ma default deny: bez polityki nikt nie widzi wierszy.',
 'Fałsz, że default deny nie obowiązuje; zwykły użytkownik nie widzi wierszy.',
])
def test_0171_rls_true_default_deny_and_refuted_false_claim(explanation):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'+explanation)
    assert _evaluate(task,code)[0]==1

