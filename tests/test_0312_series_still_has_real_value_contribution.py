"""test_0312_series_still_has_real_value_contribution — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('answer',[
 'SELECT 2*dummy + dummy*0 AS n FROM generate_series(1,5) AS dummy CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n',
 'SELECT 2*x.val AS n FROM generate_series(1,5) AS x(val) CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n',
])
def test_series_still_has_real_value_contribution(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

