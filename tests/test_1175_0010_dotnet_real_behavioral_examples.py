"""test_1175_0010_dotnet_real_behavioral_examples — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_0010_dotnet_real_behavioral_examples():
    import shutil
    if not shutil.which('dotnet'):
        pytest.skip('brak .NET SDK w PATH')
    task = get_task('cs-linq')
    bad_odd = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
    bad_empty = 'public static double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).Average();'
    good_instance = 'public double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).DefaultIfEmpty(0).Average();'
    assert _evaluate(task, task.solution, cs_compile=True)[0] == 1
    assert _evaluate(task, good_instance, cs_compile=True)[0] == 1
    assert _evaluate(task, bad_odd, cs_compile=True)[0] == 0
    assert _evaluate(task, bad_empty, cs_compile=True)[0] == 0
    query = 'public static double AverageEven(int[] numbers) { var q = from n in numbers where n % 2 == 0 select n; return q.DefaultIfEmpty(0).Average(); }'
    no_linq = '''public static double AverageEven(int[] numbers) {
        long total = 0; int count = 0;
        foreach (var n in numbers) if (n % 2 == 0) { total += n; count++; }
        return count == 0 ? 0 : (double)total / count;
    }'''
    assert _evaluate(task, query, cs_compile=True)[0] == 1
    assert _evaluate(task, no_linq, cs_compile=True)[0] == 0
    assert _evaluate(task, no_linq + '\n// .Where(x => x % 2 == 0).Average()')[0] < 1
    assert _evaluate(task, no_linq + '\n// .Where(x => x % 2 == 0).Average()', cs_compile=True)[0] == 0

