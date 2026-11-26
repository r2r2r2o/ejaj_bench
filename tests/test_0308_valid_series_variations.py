"""test_0308_valid_series_variations — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('answer',[
    'SELECT n FROM generate_series(2,10,2) AS n ORDER BY n',
    'SELECT a*2 AS n FROM generate_series(1,5) AS a ORDER BY n',
    'SELECT generate_series(1,5)*2 AS n ORDER BY n',
    'SELECT n FROM (SELECT generate_series(1,10) AS n) g WHERE n%2=0 ORDER BY n',
    'WITH s(n) AS (SELECT generate_series(2,10,2)) SELECT n FROM s ORDER BY n',
    'SELECT x.n FROM generate_series(2,10,2) AS x(n) JOIN (VALUES(1)) q(dummy) ON true ORDER BY x.n',
])
def test_valid_series_variations(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

