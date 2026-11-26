"""test_0370_series_value_projection_remains_used_with_nonnull_filter — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_series_value_projection_remains_used_with_nonnull_filter():
    answer='SELECT dummy*2 AS n FROM generate_series(1,5) dummy WHERE dummy IS NOT NULL ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

