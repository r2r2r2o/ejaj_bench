"""test_0369_singleton_series_nontrivial_or_compound_filter_is_conservatively_kept — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('where',['dummy=1','dummy>0','dummy-dummy=0 AND dummy=1'])
def test_singleton_series_nontrivial_or_compound_filter_is_conservatively_kept(where):
    answer=(f'SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
            f'CROSS JOIN generate_series(1,1) dummy WHERE {where} ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

