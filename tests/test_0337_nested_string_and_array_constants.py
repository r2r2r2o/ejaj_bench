"""test_0337_nested_string_and_array_constants — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


@pytest.mark.parametrize('expr',["length(lower('A'))","length(upper('a'))","length(trim(' a '))",
 "length(replace('ab','b',''))","length(substr('ab',1,1))","length(concat('a',''))",
 "position('a' in 'a')",'array_length(array[1],1)',"octet_length(convert_to('a','UTF8'))",
 "length(btrim(' a '))","length(translate('a','b','c'))"])
@pytest.mark.parametrize('dependent',[True,False])
def test_nested_string_and_array_constants(expr,dependent):
    value='v.n * dummy' if dependent else 'v.n + dummy*1 - dummy'
    answer=f'SELECT {value} AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series({expr},{expr}) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==(1 if dependent else 0)

