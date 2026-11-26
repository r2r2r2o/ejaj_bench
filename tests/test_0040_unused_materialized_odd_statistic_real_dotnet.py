"""test_0040_unused_materialized_odd_statistic_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


@pytest.mark.parametrize('terminal',['Count','Any'])
@pytest.mark.parametrize('predicate',['x % 2 != 0','(x & 1) == 1','Math.Abs(x % 2) == 1'])
def test_unused_materialized_odd_statistic_real_dotnet(terminal,predicate):
    code=f'''public static double AverageEven(int[] numbers) {{
 var unused = numbers.Where(x => {predicate}).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}}'''
    score,detail=_evaluate(get_task('cs-linq'),code,cs_compile=True)
    assert score==1,detail

