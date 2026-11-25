"""F0010: realne, ograniczone przykłady C#/.NET przez aktywną ocenę.

Uruchamiane wyłącznie, gdy SDK .NET jest w PATH. Nie jest to dowód dla
wszystkich wejść ani odporności na świadome manipulacje procesu.
"""
import json
import shutil
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

# Tylko wejście i oczekiwany wynik; bez zależności od zapisanego audytu .NET.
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


def test_unused_odd_query_real_dotnet():
    code='''public static double AverageEven(int[] numbers) {
 var unused = numbers.Where(x => x % 2 != 0);
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}'''
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==1


def test_constant_zero_with_unused_average_real_dotnet():
    code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (q.Any()) q.Average(); return 0; }'
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==0


def test_exact_report_odd_code_real_dotnet():
    rows=json.loads((Path(__file__).parent/'f0010_f0013_exact_original.json').read_text())
    code=next(x['answer'] for x in rows if x['finding']=='F0010')
    assert _evaluate(get_task('cs-linq'),code,cs_compile=True)[0]==0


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


def test_used_odd_statistic_changes_even_result_real_dotnet():
    code='''public static double AverageEven(int[] numbers) {
 var odd = numbers.Where(x => x % 2 != 0).Any();
 var q = numbers.Where(x => x % 2 == 0);
 return odd && q.Any() ? q.Average() : 0;
}'''
    score,detail=_evaluate(get_task('cs-linq'),code,cs_compile=True)
    assert score==0,detail
