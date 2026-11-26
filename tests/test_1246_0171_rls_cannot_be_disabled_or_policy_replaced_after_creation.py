"""test_1246_0171_rls_cannot_be_disabled_or_policy_replaced_after_creation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('extra',[
 'ALTER TABLE dokumenty DISABLE ROW LEVEL SECURITY;',
 'ALTER TABLE ONLY public."dokumenty" DISABLE ROW LEVEL SECURITY;',
 'ALTER POLICY p ON dokumenty USING (true);',
 'DROP POLICY p ON dokumenty;',
])
def test_0171_rls_cannot_be_disabled_or_policy_replaced_after_creation(extra):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          +extra+'\nBez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0

