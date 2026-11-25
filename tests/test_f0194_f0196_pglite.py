"""Regresje PGlite: rzeczywisty PostgreSQL/WASM, nie serwer zdalny."""
import json
from pathlib import Path
import shutil
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.native_ext import pg_runner_path

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')
cases=json.loads((Path(__file__).parent/'f0194_f0196_original_answers.json').read_text())

@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_cases(case):
    task=get_task(case['key'])
    fail=(case['finding']=='F0194' and case['label']=='pending_original_sql_reference') or case['label'] in ('no_required_generate_series','text_type_and_wrong_column_aliases')
    assert _evaluate(task,case['answer'])[0]==(0 if fail else 1)

def test_pg_integer_type_even_with_correct_alias():
    answer="SELECT dane->>'typ' AS typ, dane->>'czas' AS czas FROM zdarzenia"
    assert _evaluate(get_task('pg-typ-jsonb'),answer)[0]==0

def test_unused_series_in_cross_join_is_rejected():
    answer='SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY v.n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

@pytest.mark.parametrize('answer',[
    'SELECT n FROM generate_series(2,10,2) AS n ORDER BY n',
    'SELECT a*2 AS n FROM generate_series(1,5) AS a ORDER BY n',
    'SELECT generate_series(1,5)*2 AS n ORDER BY n',
    'SELECT n FROM (SELECT generate_series(1,10) AS n) g WHERE n%2=0 ORDER BY n',
    'WITH s(n) AS (SELECT generate_series(2,10,2)) SELECT n FROM s ORDER BY n',
    'SELECT x.n FROM generate_series(2,10,2) AS x(n) JOIN (VALUES(1)) q(dummy) ON true ORDER BY x.n',
])
def test_valid_series_variations(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

@pytest.mark.parametrize('answer',[
 'SELECT v.n + dummy*0 AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n',
])
def test_series_dependency_is_not_just_syntactic(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_unused_series_in_independent_exists_is_rejected():
    answer='SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) WHERE EXISTS (SELECT 1 FROM generate_series(1,1)) ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_series_subtracted_from_itself_is_not_real_dependency():
    answer='SELECT v.n + dummy - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

@pytest.mark.parametrize('answer',[
 'SELECT 2*dummy + dummy*0 AS n FROM generate_series(1,5) AS dummy CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n',
 'SELECT 2*x.val AS n FROM generate_series(1,5) AS x(val) CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n',
])
def test_series_still_has_real_value_contribution(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_real_series_plus_cancelled_term_remains_valid():
    answer='SELECT 2*dummy + dummy - dummy AS n FROM generate_series(1,5) AS dummy CROSS JOIN (VALUES(1),(2)) AS q(x) WHERE q.x=1 ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_multiply_one_then_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


@pytest.mark.parametrize('answer', [
 'SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n',
 'SELECT v.n + dummy - 1 AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy ORDER BY n',
])
def test_counterfactual_preserves_real_singleton_series_dependency(answer):
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_constant_arithmetic_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1+0,1) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_counterfactual_handles_nested_comments():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(/* outer /* inner */ */ 1, 1) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

def test_series_whitelisted_abs_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(abs(1),abs(1)) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_whitelisted_function_with_real_dependency_passes():
    answer='SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(abs(1),abs(1)) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_numeric_cast_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(abs(1)::int,abs(1)::int) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_explicit_numeric_cast_with_real_dependency_passes():
    answer='SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(abs(1)::int,abs(1)::int) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_quoted_identifier_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS "dummy" ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


@pytest.mark.parametrize('tail', [
  "AND 'generate_series(1,1)' = 'generate_series(1,1)'",
  "AND $$generate_series(1,1)$$ = $$generate_series(1,1)$$",
])
def test_quoted_text_with_decoy_function_is_not_rewritten(tail):
    answer=f'SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(1,1) AS dummy WHERE true {tail} ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_coalesce_null_cancel_is_rejected():
    answer='SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(coalesce(NULL,1),coalesce(NULL,1)) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_quoted_literal_function_argument_cancellation_rejected():
    answer="SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length('a'),length('a')) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_length_literal_series_real_dependency():
    answer="SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length($$a$$),length($$a$$)) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_nested_chr_cancellation_rejected():
    answer="SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(chr(97)),length(chr(97))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_nested_chr_series_real_dependency():
    answer="SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(chr(97)),length(chr(97))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_nested_ascii_function_cancellation_rejected():
    answer="SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(ascii(chr(97))-96,ascii(chr(97))-96) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


@pytest.mark.parametrize('expr',["ascii('a')-96",'cast(1 as integer)','sign(1)::int',"strpos('a','a')","bit_length('a')/8",'sqrt(1)::int'])
@pytest.mark.parametrize('dependent',[True,False])
def test_additional_constant_forms_and_real_dependency(expr,dependent):
    value='v.n * dummy' if dependent else 'v.n + dummy*1 - dummy'
    answer=f'SELECT {value} AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series({expr},{expr}) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==(1 if dependent else 0)

def test_nested_reverse_cancellation_rejected():
    answer="SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(reverse('a')),length(reverse('a'))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_three_probe_polynomial_has_real_value_dependency():
    def term(n):
        return (n-1)*n*(n-2)
    assert [term(n) for n in (0,1,2,3)] == [0,0,0,6]

def test_more_counterfactual_probes_preserve_polynomial_dependency():
    answer=('SELECT v.n + (dummy-1)*dummy*(dummy-2) AS n '
      'FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_nested_reverse_actual_dependency_is_preserved():
    answer="SELECT v.n * dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(reverse('a')),length(reverse('a'))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_higher_degree_polynomial_is_not_identically_zero():
    def term(n): return (n-1)*n*(n-2)*(n+1)*(n-3)
    assert all(term(n)==0 for n in (-1,0,1,2,3))
    assert term(4)!=0

def test_real_high_degree_polynomial_dependency_is_not_rejected():
    answer=('SELECT v.n + (dummy-1)*dummy*(dummy-2)*(dummy+1)*(dummy-3) AS n '
      'FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


@pytest.mark.parametrize('expr',["length(lower('A'))","length(upper('a'))","length(trim(' a '))",
 "length(replace('ab','b',''))","length(substr('ab',1,1))","length(concat('a',''))",
 "position('a' in 'a')",'array_length(array[1],1)',"octet_length(convert_to('a','UTF8'))",
 "length(btrim(' a '))","length(translate('a','b','c'))"])
@pytest.mark.parametrize('dependent',[True,False])
def test_nested_string_and_array_constants(expr,dependent):
    value='v.n * dummy' if dependent else 'v.n + dummy*1 - dummy'
    answer=f'SELECT {value} AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series({expr},{expr}) AS dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==(1 if dependent else 0)

def test_lpad_constant_cancellation_detected_in_plan():
    answer="SELECT v.n + dummy*1 - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) CROSS JOIN generate_series(length(lpad('a',1,'x')),length(lpad('a',1,'x'))) AS dummy ORDER BY n"
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_asymmetric_subtraction_retains_series_dependency():
    answer=('SELECT v.n + dummy - dummy*2 + 1 AS n '
        'FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) '
        'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


@pytest.mark.parametrize('arg',["1","length(lpad('a',1,'x'))"])
@pytest.mark.parametrize('expression',['v.n + dummy*1 - dummy','v.n + dummy*0'])
def test_cancelled_projection_with_required_series_filter(arg,expression):
    answer=f'SELECT {expression} AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series({arg},{arg}) AS dummy WHERE dummy=1 ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_equal_scaled_series_terms_are_rejected():
    answer=('SELECT v.n + dummy*2 - dummy*2 AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

def test_different_scaled_series_terms_remain_valid():
    answer=('SELECT v.n + dummy*2 - dummy - 1 AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_algebraically_equal_scaled_terms_are_rejected():
    answer=('SELECT v.n + dummy*2 - dummy - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_cancellation_via_repeated_multiplication_detected():
    answer=('SELECT v.n + dummy*dummy - dummy*dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

def test_distinct_nonlinear_terms_with_real_dependency_accepted():
    answer=('SELECT v.n + dummy*dummy - dummy*2 + 1 AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_identical_immutable_function_calls_cancel():
    answer=('SELECT v.n + abs(dummy) - abs(dummy) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) AS dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


@pytest.mark.parametrize('where',['dummy=1','dummy>0'])
def test_zero_width_series_scan_still_used_in_filter(where):
    answer=f'SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series(1,1) dummy WHERE {where} ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_abs_different_expression_has_real_dependency():
    answer=('SELECT v.n + abs(dummy) - dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_identical_gcd_function_calls_cancel():
    answer=('SELECT v.n + gcd(dummy,1) - gcd(dummy,1) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_correlated_series_can_control_cardinality_with_zero_width():
    answer=('SELECT v.n FROM (VALUES (2),(4),(6),(8),(10),(12)) v(n) '
      'CROSS JOIN LATERAL generate_series(1,CASE WHEN v.n=12 THEN 0 ELSE 1 END) g ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_different_gcd_calls_keep_dependency():
    answer=('SELECT v.n + gcd(dummy,1) - gcd(dummy,2) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_catalog_immutable_lcm_cancellation_rejected():
    answer=('SELECT v.n + lcm(dummy,1) - lcm(dummy,1) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_catalog_immutable_hash_cancellation_rejected():
    answer=('SELECT v.n + hashint4(dummy) - hashint4(dummy) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

def test_catalog_volatile_random_is_not_treated_as_immutable():
    answer=('SELECT v.n + random(dummy,dummy) - random(dummy,dummy) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_repeated_modulo_cancellation_is_rejected():
    answer=('SELECT v.n + (dummy % 2) - (dummy % 2) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_shadowed_immutable_catalog_name_is_not_treated_as_builtin():
    # Direct runner with trusted temporary setup: an EXPLAIN plan may omit the
    # schema of a user function on search_path. It must not be identified as
    # the immutable pg_catalog.lcm merely by its name.
    from localbench.native_ext import _run_postgres_impl
    setup=('CREATE SCHEMA custom; '
        'CREATE FUNCTION custom.lcm(integer,integer) RETURNS integer '
        'LANGUAGE plpgsql VOLATILE AS $$ BEGIN RETURN $1; END $$; '
        'SET search_path TO custom,pg_catalog;')
    answer=('SELECT v.n + lcm(dummy,1) - lcm(dummy,1) AS n '
        'FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
        'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    result=_run_postgres_impl(answer,setup,[(2,),(4,),(6,),(8,),(10,)],
        required_columns={0:'n'},require_series=True)
    assert result['passed'], result


def test_repeated_integer_division_cancellation_is_rejected():
    answer=('SELECT v.n + (dummy / 2) - (dummy / 2) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0

def test_modulo_contribution_with_real_dependency_is_accepted():
    answer=('SELECT v.n + (dummy % 3) - 1 AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_simple_case_expression_cancellation_is_rejected():
    term='(CASE WHEN dummy=1 THEN 1 ELSE 0 END)'
    answer=f'SELECT v.n + {term} - {term} AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series(1,1) dummy ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_custom_operator_disables_algebraic_cancellation_assumption():
    from localbench.native_ext import _run_postgres_impl
    setup=('CREATE SCHEMA custom; '
        'CREATE FUNCTION custom.myadd(integer,integer) RETURNS integer '
        'LANGUAGE plpgsql VOLATILE AS $$ BEGIN RETURN $1 OPERATOR(pg_catalog.+) $2; END $$; '
        'CREATE OPERATOR custom.+ (LEFTARG=integer, RIGHTARG=integer, FUNCTION=custom.myadd); '
        'SET search_path TO custom,pg_catalog;')
    answer=('SELECT v.n + (dummy % 2) - (dummy % 2) AS n '
        'FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
        'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    result=_run_postgres_impl(answer,setup,[(2,),(4,),(6,),(8,),(10,)],
        required_columns={0:'n'},require_series=True)
    assert result['passed'],result


def test_series_cardinality_used_by_count_aggregate():
    answer=('SELECT v.n * count(*) AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy GROUP BY v.n ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_series_cardinality_can_affect_limit():
    answer=('SELECT v.n FROM (VALUES (2),(4),(6),(8),(10),(12)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n LIMIT 5')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_redundant_singleton_join_under_distinct_is_rejected():
    answer=('SELECT DISTINCT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
        'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


def test_case_result_with_real_dependency_passes():
    answer=('SELECT v.n + CASE WHEN dummy=1 THEN 0 ELSE 1 END AS n '
      'FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_distinct_with_predicate_dependency_passes():
    answer=('SELECT DISTINCT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy WHERE dummy=1 ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1

def test_distinct_with_value_dependency_passes():
    answer=('SELECT DISTINCT v.n*dummy AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
      'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_custom_equality_disables_case_cancellation_assumption():
    from localbench.native_ext import _run_postgres_impl
    setup=('CREATE SCHEMA custom; '
      'CREATE FUNCTION custom.eq(integer,integer) RETURNS boolean LANGUAGE plpgsql VOLATILE '
      'AS $$ BEGIN RETURN $1 OPERATOR(pg_catalog.=) $2; END $$; '
      'CREATE OPERATOR custom.= (LEFTARG=integer, RIGHTARG=integer, FUNCTION=custom.eq); '
      'SET search_path TO custom,pg_catalog;')
    term='(CASE WHEN dummy=1 THEN 1 ELSE 0 END)'
    answer=f'SELECT v.n + {term} - {term} AS n FROM (VALUES (2),(4),(6),(8),(10)) v(n) CROSS JOIN generate_series(1,1) dummy ORDER BY n'
    result=_run_postgres_impl(answer,setup,[(2,),(4,),(6,),(8,),(10,)],required_columns={0:'n'},require_series=True)
    assert result['passed'],result


@pytest.mark.parametrize('where',[
 'dummy=dummy',
 'dummy IS NOT NULL',
 'dummy-dummy=0',
 'dummy*0=0',
 '0*dummy=0',
])
def test_singleton_series_under_known_tautological_filter_does_not_contribute(where):
    answer=(f'SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
            f'CROSS JOIN generate_series(1,1) dummy WHERE {where} ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==0


@pytest.mark.parametrize('where',['dummy=1','dummy>0','dummy-dummy=0 AND dummy=1'])
def test_singleton_series_nontrivial_or_compound_filter_is_conservatively_kept(where):
    answer=(f'SELECT v.n FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
            f'CROSS JOIN generate_series(1,1) dummy WHERE {where} ORDER BY n')
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1


def test_series_value_projection_remains_used_with_nonnull_filter():
    answer='SELECT dummy*2 AS n FROM generate_series(1,5) dummy WHERE dummy IS NOT NULL ORDER BY n'
    assert _evaluate(get_task('pg-generate-series'),answer)[0]==1
