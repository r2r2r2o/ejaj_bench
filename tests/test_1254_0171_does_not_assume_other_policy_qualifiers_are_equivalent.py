"""test_1254_0171_does_not_assume_other_policy_qualifiers_are_equivalent — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('qualifier',[
 'AS RESTRICTIVE ', 'FOR UPDATE ', 'TO alice ', 'TO "PUBLIC" ',
 'AS RESTRICTIVE FOR SELECT TO PUBLIC ',
])
def test_0171_does_not_assume_other_policy_qualifiers_are_equivalent(qualifier):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON dokumenty {qualifier}USING (wlasciciel=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0

