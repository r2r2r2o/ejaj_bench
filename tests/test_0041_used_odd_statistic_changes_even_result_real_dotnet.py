"""test_0041_used_odd_statistic_changes_even_result_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


def test_used_odd_statistic_changes_even_result_real_dotnet():
    code='''public static double AverageEven(int[] numbers) {
 var odd = numbers.Where(x => x % 2 != 0).Any();
 var q = numbers.Where(x => x % 2 == 0);
 return odd && q.Any() ? q.Average() : 0;
}'''
    score,detail=_evaluate(get_task('cs-linq'),code,cs_compile=True)
    assert score==0,detail

