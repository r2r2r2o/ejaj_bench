"""test_0037_unused_odd_query_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


def test_unused_odd_query_real_dotnet():
    code='''public static double AverageEven(int[] numbers) {
 var unused = numbers.Where(x => x % 2 != 0);
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}'''
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==1

