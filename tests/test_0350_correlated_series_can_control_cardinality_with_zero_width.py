"""test_0350_correlated_series_can_control_cardinality_with_zero_width — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_correlated_series_can_control_cardinality_with_zero_width():
    answer=('SELECT v.n FROM (VALUES (2),(4),(6),(8),(10),(12)) v(n) '
      'CROSS JOIN LATERAL generate_series(1,CASE WHEN v.n=12 THEN 0 ELSE 1 END) g ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

