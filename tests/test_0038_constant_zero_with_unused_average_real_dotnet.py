"""test_0038_constant_zero_with_unused_average_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


def test_constant_zero_with_unused_average_real_dotnet():
    code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (q.Any()) q.Average(); return 0; }'
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==0

