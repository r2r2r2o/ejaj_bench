"""test_1251_0171_quoted_identifier_case_and_balanced_quotes — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('table,column',[
 ('"DOKUMENTY"','wlasciciel'),('"Dokumenty"','wlasciciel'),
 ('dokumenty','"WLASCICIEL"'),('dokumenty','"Wlasciciel"'),
 ('"PUBLIC".dokumenty','wlasciciel'),('dokumenty','"wlasciciel'),
])
def test_0171_quoted_identifier_case_and_balanced_quotes(table,column):
    code=(f'ALTER TABLE {table} ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON {table} FOR SELECT USING ({column}=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0

