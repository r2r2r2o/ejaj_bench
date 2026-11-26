"""test_0306_pg_integer_type_even_with_correct_alias — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_pg_integer_type_even_with_correct_alias():
    answer="SELECT dane->>'typ' AS typ, dane->>'czas' AS czas FROM zdarzenia"
    assert _evaluate(get_task('pg-typ-jsonb'),answer)[0]==0

