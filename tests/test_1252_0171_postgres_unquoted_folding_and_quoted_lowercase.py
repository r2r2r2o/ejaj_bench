"""test_1252_0171_postgres_unquoted_folding_and_quoted_lowercase — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('table,column',[
 ('dokumenty','wlasciciel'),('DOKUMENTY','WLASCICIEL'),
 ('"dokumenty"','"wlasciciel"'),('"public"."dokumenty"','"wlasciciel"'),
 ('PUBLIC.DOKUMENTY','WLASCICIEL'),
])
def test_0171_postgres_unquoted_folding_and_quoted_lowercase(table,column):
    code=(f'ALTER TABLE {table} ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY "P" ON {table} FOR SELECT USING ({column}=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1

