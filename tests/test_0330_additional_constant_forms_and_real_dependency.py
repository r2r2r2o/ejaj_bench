"""test_0330_additional_constant_forms_and_real_dependency — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('expr',["ascii('a')-96",'cast(1 as integer)','sign(1)::int',"strpos('a','a')","bit_length('a')/8",'sqrt(1)::int'])
@pytest.mark.parametrize('dependent',[True,False])
def test_additional_constant_forms_and_real_dependency(expr,dependent):
    value='v.n * dummy' if dependent else 'v.n + dummy*1 - dummy'
    answer=f'SELECT {value} AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series({expr},{expr}) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==(1 if dependent else 0)

