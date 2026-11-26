"""test_0340_cancelled_projection_with_required_series_filter — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('arg',["1","length(lpad('a',1,'x'))"])
@pytest.mark.parametrize('expression',['v.n + dummy*1 - dummy','v.n + dummy*0'])
def test_cancelled_projection_with_required_series_filter(arg,expression):
    answer=f'SELECT {expression} AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series({arg},{arg}) AS dummy WHERE dummy=1 ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

