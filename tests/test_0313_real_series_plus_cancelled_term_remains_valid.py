"""test_0313_real_series_plus_cancelled_term_remains_valid — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_real_series_plus_cancelled_term_remains_valid():
    answer='SELECT 2*dummy + dummy - dummy AS n FROM generate_series(1,5) AS dummy CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

