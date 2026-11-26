"""test_0334_nested_reverse_actual_dependency_is_preserved — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_nested_reverse_actual_dependency_is_preserved():
    answer="SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(reverse('a')),length(reverse('a'))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

