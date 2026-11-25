"""Syntetyczne świadki otwartych problemów shardu 07 (nie oryginalny bundle)."""
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task


def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('answer', [
    '<Project><Target Name="WypiszInfo" AfterTargets="Build" Condition="false"><Message Importance="high" Text="$(Configuration)"/></Target></Project>',
    '<Project><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)" Condition="false"/></Target></Project>',
    '<Project><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)"/></Target><Target Name="WypiszInfo" BeforeTargets="Build" /></Project>',
    '<Garbage><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)"/></Target></Garbage>',
])
def test_target_dead_condition_and_override_are_not_passing(answer):
    assert effective_score(score('msbuild-target',answer))==0


def test_dotnet_output_option_is_not_project_argument():
    t=get_task('msbuild-dotnet-cli')
    bad=t.solution.replace('dotnet build app -c Release','dotnet build -o app -c Release').replace('dotnet test app','dotnet test --output app')
    assert effective_score(score(t.key,bad))==0
    good=t.solution.replace('dotnet build app -c Release','dotnet build --configuration Release app')
    assert score(t.key,good)==1


@pytest.mark.parametrize('answer', [
    '0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg){\n// cfg.count ?? 0\nreturn cfg.count || 10;\n}\n```',
    '0 to falsy, || zwraca 10.\n```js\nfunction getCount(cfg){ /* return cfg.count ?? 0; */ return cfg.count || 10; }\n```',
])
def test_zero_fallback_not_satisfied_by_comment(answer):
    assert effective_score(score('edge-falsy-zero',answer))==0


@pytest.mark.parametrize('expr', ['cfg.count ?? 0', 'cfg["count"] ?? 0', "cfg['count'] ?? 0", 'cfg?.count ?? 0', '(cfg.count) ?? 0'])
def test_zero_fallback_equivalent_direct_returns(expr):
    answer='0 jest falsy i || daje 10.\n```js\nfunction getCount(cfg){ return '+expr+'; }\n```'
    assert score('edge-falsy-zero',answer)==1


@pytest.mark.parametrize('answer', [
    '?? tylko dla null i undefined; || dla wartości falsy. false ?? 3 daje 3, false || 3 daje false.',
    "?? wybiera prawą stronę dla null i undefined, || dla falsy. 0 ?? 5 = 5; 0 || 5 = 0.",
])
def test_nullish_incorrect_claimed_result_is_not_passing(answer):
    assert effective_score(score('js-nullish',answer))==0


def test_nullish_correct_false_example():
    answer='?? tylko dla null i undefined, || dla falsy. false ?? 3 daje false, false || 3 daje 3.'
    assert score('js-nullish',answer)==1


def test_sql_window_after_region_filter_is_not_global_denominator():
    bad='Mianownik dla firmy przed filtr regionu, CTE; błędna wersja bez podzapytania daje 100%.\n```sql\nSELECT region, SUM(amount) / SUM(SUM(amount)) OVER () FROM sales WHERE region = \'A\' GROUP BY region;\n```'
    assert effective_score(score('olap-u-współczynnik-u-dynamiczny',bad))==0


def test_sql_window_before_outer_filter_is_not_flagged():
    from localbench.tasks._shard07_domain import _region_filtered_window
    sql="WITH total AS (SELECT region,amount,SUM(amount) OVER() AS whole FROM sales) SELECT region,amount/whole FROM total WHERE region='A'"
    assert not _region_filtered_window(sql)
    assert not _region_filtered_window("SELECT region,amount/SUM(amount) OVER() FROM sales WHERE rok=2024")


def test_msbuild_choose_respects_order_and_overrides():
    good='''<Project><Choose><When Condition="'$(Configuration)' == 'Debug'"><PropertyGroup><DefineConstants>TRACE;DEBUG</DefineConstants><Optimize>false</Optimize></PropertyGroup></When><Otherwise><PropertyGroup><Optimize>true</Optimize><DebugType>none</DebugType></PropertyGroup></Otherwise></Choose></Project>'''
    assert score('msbuild-config',good)==1
    base=get_task('msbuild-config').solution
    bad=base.replace('</Project>', '''<Choose><When Condition="'$(Configuration)' == 'Release'"><PropertyGroup><DebugType>portable</DebugType></PropertyGroup></When></Choose></Project>''')
    assert score('msbuild-config',bad)<1


def test_msbuild_config_import_is_not_silently_ignored():
    base=get_task('msbuild-config').solution
    answer=base.replace('</Project>','<Import Project="external.props" /></Project>')
    assert score('msbuild-config',answer)==0


@pytest.mark.parametrize('key,definition',[
 ('js-array-metody','export function groupBy(){return {}}'),
 ('js-flatten','export function flatten(){return []}'),
 ('js-debounce','export function debounce(){return ()=>{}}'),
])
def test_js_candidate_plain_pass_and_exit_cannot_skip_trusted_assertions(key,definition):
    answer="console.log('PASS'); process.exit(0);\n" + definition
    assert score(key,answer)==0


def test_legacy_js_test_conditional_marker_does_not_run_unconditionally():
    from localbench.tasks._ext import js_eval
    ev=js_eval('', "if (f() === 2) console.log('PASS');")
    assert ev("console.log('PASS'); function f(){return 1;}")[0]==0
    assert ev('function f(){return 2;}')[0]==1


@pytest.mark.parametrize('a,b', [('0,6','0,4'),('.6','.4'),('3/5','2/5'),('60%','40%'),('0,3/0,5','0,2/0,5')])
def test_conditional_probabilities_accept_equivalent_numeric_formats(a,b):
    answer=f'Warunkowanie zmienia rozkład: P(X=1 | X>=1)={a}; P(X=2 | X>=1)={b}. E=1,4.'
    assert score('prob-u-oczekiwanie-warunkowe',answer)==1


def test_conditional_probability_does_not_accept_wrong_fraction_with_correct_tail():
    bad='Warunkowanie: P(1)=0,2/0,5=0,6; P(2)=0,4. E=1,4.'
    assert effective_score(score('prob-u-oczekiwanie-warunkowe',bad))==0


def test_only_async_architecture_does_not_cross_effective_threshold():
    answer='Asynchronicznie przez SQS z pollingiem, nie zwiększaj timeout. Synchroniczne API nie powinno trwać 12 s.'
    assert effective_score(score('aws-lambda-limit',answer))==0


def test_msbuild_wrong_single_config_property_does_not_cross_threshold():
    answer=get_task('msbuild-config').solution.replace('<DebugType>none</DebugType>','<DebugType>portable</DebugType>')
    assert effective_score(score('msbuild-config',answer))==0


def test_correct_masses_with_wrong_conditional_expectation_do_not_pass():
    answer='Warunkowanie: P(1)=0,6 oraz P(2)=0,4. E=1,6.'
    assert effective_score(score('prob-u-oczekiwanie-warunkowe',answer))==0


@pytest.mark.parametrize('key,bad', [
 ('aws-cli-s3', "cutoff='niedawno'; aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ --query \"Contents[?LastModified<`$cutoff`].Key\" --output text > stare.txt"),
 ('aws-cli-cloudwatch', "end=$(date +%s); start=$((end-900)); aws logs start-query --log-group-name /aws/lambda/api --start-time $start --end-time $end --query-string 'filter level=ERROR | stats count(*) by endpoint' --query queryId --output text"),
])
def test_incomplete_aws_contract_does_not_cross_threshold(key,bad):
    assert effective_score(score(key,bad))==0


def test_js_marker_does_not_rewrite_quoted_text_or_comments():
    from localbench.tasks._ext import js_eval
    harness='''const text = "console.log('PASS')"; // console.log('PASS')
if (text !== "console.log('PASS')") throw Error('altered string');
if (f() === 2) console.log('PASS');'''
    assert js_eval('',harness)('function f(){return 2;}')[0]==1
