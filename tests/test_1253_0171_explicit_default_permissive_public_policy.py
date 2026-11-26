"""test_1253_0171_explicit_default_permissive_public_policy — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('qualifier',[
 '', 'AS PERMISSIVE ', 'FOR ALL ', 'TO PUBLIC ',
 'AS PERMISSIVE FOR SELECT TO PUBLIC ', 'AS PERMISSIVE FOR ALL TO PUBLIC ',
])
def test_0171_explicit_default_permissive_public_policy(qualifier):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON dokumenty {qualifier}USING (wlasciciel=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1

