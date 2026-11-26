"""test_0036_predicate_on_real_dotnet — wyodrębnione z tests/test_audit_dotnet_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import shutil

PREDICATES = [
    ('x % 2 == 0', 1),
    ('!(x % 2 != 0)', 1),
    ('x % 2 != 0 ? false : true', 1),
    ('(x % 2 != 0) == false', 1),
    ('x % 2 != 0 == false', 1),
    ('(x % 2 != 0 && false) || x % 2 == 0', 1),
    ('x % 2 != 0', 0),
    ('(x % 2) != 0', 0),
    ('0 != x % 2', 0),
    ('(x & 1) == 1', 0),
    ('Math.Abs(x % 2) == 1', 0),
    ('x % 2 == -1', 0),
    ('x % 2 == 0 ? false : true', 0),
    ('(x % 2 != 0) && x != 1', 0),
]


pytestmark=pytest.mark.skipif(not shutil.which('dotnet'),reason='brak .NET SDK w PATH')


@pytest.mark.parametrize(('predicate', 'expected'), PREDICATES, ids=[case[0] for case in PREDICATES])
def test_predicate_on_real_dotnet(predicate, expected):
    code=('public static double AverageEven(int[] numbers) { var q = numbers.Where(x => '
          +predicate+'); return q.Any() ? q.Average() : 0; }')
    score,detail=_evaluate(get_task('cs-linq'),code,cs_compile=True)
    assert score==expected,detail

