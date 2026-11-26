"""test_0315_counterfactual_preserves_real_singleton_series_dependency — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('answer', [
 'SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n',
 'SELECT v.n + dummy - 1 AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n',
])
def test_counterfactual_preserves_real_singleton_series_dependency(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

