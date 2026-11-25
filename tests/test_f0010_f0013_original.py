"""Pierwotne przykłady: C# oceniany statycznie, SQL w workerze."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

CS_ODD='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
WINDOW='''SELECT AVG(wartosc) AS mediana FROM (
  SELECT wartosc, ROW_NUMBER() OVER (ORDER BY wartosc) AS rn,
         COUNT(*) OVER () AS n FROM pomiar) t
WHERE rn IN ((n + 1) / 2, (n + 2) / 2)'''
MEDIAN_ALT='SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)'

def test_cs_original_and_reference_static():
 t=get_task('cs-linq')
 assert _evaluate(t,CS_ODD)[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_sql_original_and_compliant_queries():
 t=get_task('u-top-sql-mediana')
 assert _evaluate(t,WINDOW)[0]==0
 assert _evaluate(t,MEDIAN_ALT)[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,'-- no OVER window here\n'+t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

@pytest.mark.parametrize('answer',[
 'SELECT 30',
 'SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 1 OFFSET ((SELECT COUNT(*) FROM pomiar)-1)/2',
])
def test_further_data_reject_constant_and_odd_only(answer):
 assert _evaluate(get_task('u-top-sql-mediana'),answer)[0]==0


def test_exact_report_payloads_are_not_just_normalized_equivalents():
 import hashlib
 import json
 from pathlib import Path
 cases=json.loads((Path(__file__).parent/'f0010_f0013_exact_original.json').read_text())
 replay=json.loads((Path(__file__).parent.parent/'docs/audyty/replay-zalaczonych.json').read_text())['cases']
 for c in cases:
  row=next(r for r in replay if r['finding']==c['finding'] and r['task']==c['key'] and r['label']==c['label'])
  assert hashlib.sha256(c['answer'].encode()).hexdigest()==row['answer_sha256']
  assert _evaluate(get_task(c['key']),c['answer'])[0]==0


@pytest.mark.parametrize('predicate',[
 'x => x % 2 != 0 ? false : true',
 'x => (x % 2 != 0) == false',
 'x => x % 2 != 0 == false',
 'x => !(x % 2 != 0)',
])
def test_cs_even_predicate_not_misclassified_from_odd_prefix(predicate):
 code=f'public static double AverageEven(int[] numbers) {{ var q = numbers.Where({predicate}); return q.Any() ? q.Average() : 0; }}'
 assert _evaluate(get_task('cs-linq'),code)[0]==1

def test_cs_even_condition_inverted_by_ternary_is_rejected():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0 ? false : true); return q.Any() ? q.Average() : 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==0


def test_cs_odd_conjunction_is_still_rejected():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => (x % 2 != 0) && x != 1); return q.Any() ? q.Average() : 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==0

def test_cs_disjunction_can_cancel_odd_condition():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => (x % 2 != 0 && false) || x % 2 == 0); return q.Any() ? q.Average() : 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==1


def test_predicate_truth_table_independently_covers_negative_integers():
 # C# integer remainder has the dividend's sign; avoid relying on Python's %.
 for x in range(-101,102):
  remainder=x-(abs(x)//2 * (1 if x>=0 else -1))*2
  expected=(remainder==0)
  assert (False if remainder!=0 else True)==expected
  assert ((remainder!=0)==False)==expected
  assert (False if remainder==0 else True)==(not expected)


def test_cs_linq_unused_average_and_constant_return_is_rejected():
 code='public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (q.Any()) q.Average(); return 0; }'
 assert _evaluate(get_task('cs-linq'),code)[0]==0

@pytest.mark.parametrize('code',[
 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 == 0); if (!q.Any()) return 0; return q.Average(); }',
 'public static double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).DefaultIfEmpty(0).Average(); double Other() { return 0; }',
])
def test_cs_linq_correct_zero_branch_and_expression_body_are_not_constant_returns(code):
 assert _evaluate(get_task('cs-linq'),code)[0]==1


def test_unused_deferred_odd_query_does_not_reject_correct_even_query():
 code='''public static double AverageEven(int[] numbers) {
 var unused = numbers.Where(x => x % 2 != 0);
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==1

def test_odd_query_used_later_is_not_considered_unused():
 code='''public static double AverageEven(int[] numbers) {
 var q = numbers.Where(x => x % 2 != 0);
 return q.Any() ? q.Average() : 0;
}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==0


@pytest.mark.parametrize('terminal',['Count','Any'])
@pytest.mark.parametrize('predicate',['x % 2 != 0','(x & 1) == 1','Math.Abs(x % 2) == 1'])
def test_unused_pure_materialized_odd_statistic_does_not_reject_even_result(terminal,predicate):
 code=f'''public static double AverageEven(int[] numbers) {{
 var unused = numbers.Where(x => {predicate}).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==1

@pytest.mark.parametrize('terminal',['Count','Any'])
def test_used_materialized_odd_statistic_not_assumed_irrelevant(terminal):
 code=f'''public static double AverageEven(int[] numbers) {{
 var result = numbers.Where(x => x % 2 != 0).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return result ? q.Average() : 0;
}}''' if terminal=='Any' else f'''public static double AverageEven(int[] numbers) {{
 var result = numbers.Where(x => x % 2 != 0).{terminal}();
 var q = numbers.Where(x => x % 2 == 0);
 return result > 0 ? q.Average() : 0;
}}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==0


def test_unused_odd_compound_materialized_predicate_is_not_assumed_pure():
 code='''public static double AverageEven(int[] numbers) {
 var unused = numbers.Where(x => x % 2 != 0 && Touch(x)).Count();
 var q = numbers.Where(x => x % 2 == 0);
 return q.Any() ? q.Average() : 0;
}'''
 assert _evaluate(get_task('cs-linq'),code)[0]==0
