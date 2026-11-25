"""Syntetyczne świadki dalszego przeglądu shardu 07."""
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task


def test_msbuild_target_must_be_direct_child():
    task=get_task('msbuild-target')
    bad=task.solution.replace('<Project>','<Project><ItemGroup>').replace('</Project>','</ItemGroup></Project>')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_msbuild_target_unknown_dependency_not_counted():
    task=get_task('msbuild-target')
    bad=task.solution.replace('AfterTargets="Build"', 'AfterTargets="Build" DependsOnTargets="NoSuchTarget"')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_msbuild_target_known_successful_dependency_and_failed_dependency():
    task=get_task('msbuild-target')
    core=task.solution.replace('AfterTargets="Build"', 'AfterTargets="Build" DependsOnTargets="Prep"')
    good=core.replace('</Project>','<Target Name="Prep"><Message Text="OK" /></Target></Project>')
    bad=core.replace('</Project>','<Target Name="Prep"><Error Text="fatal" /></Target></Project>')
    score,detail=_evaluate(task,good)
    assert score==1,detail
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_msbuild_config_rejects_unknown_import_group():
    task=get_task('msbuild-config')
    bad=task.solution.replace('</Project>', '<ImportGroup><Import Project="override.props" /></ImportGroup></Project>')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('mutation', [
 lambda s:s.replace('LastModified<','LastModified<='),
 lambda s:s.replace('].Key','].LastModified'),
 lambda s:"unused='30 * 24 * 60 * 60'\n"+s.replace('30 * 24 * 60 * 60','31 * 24 * 60 * 60'),
])
def test_s3_exact_cutoff_comparison_and_key_projection(mutation):
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,mutation(task.solution))
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_cloudwatch_start_end_order_is_not_reversed():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('--start-time "$start" --end-time "$end"','--start-time "$end" --end-time "$start"')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

@pytest.mark.parametrize('example',[
 'Niech x = 0; x ?? 5 daje 0, x || 5 daje 5.',
 'const empty = ""; empty ?? "x" = "", empty || "x" = "x".',
 '0n ?? 5n daje 0n, 0n || 5n daje 5n.',
])
def test_nullish_accepts_bound_variable_or_zero_bigint(example):
    answer='?? dla null i undefined, || dla falsy. '+example
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score==1,detail

@pytest.mark.parametrize('example',[
 "0 ?? 'A' daje 0, 0 || 'A' daje 'a'.",
 'Niech x = 0; x ?? 5 daje 5, x || 5 daje 5.',
 'Niech x = 0; x = 1; x ?? 5 daje 1, x || 5 daje 1.',
 '0n ?? 0n daje 0n, 0n || 0n daje 0n.',
])
def test_nullish_rejects_wrong_results_or_unresolved_reassignment(example):
    answer='?? dla null i undefined, || dla falsy. '+example
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert effective_score(score)==0,detail


def test_untrusted_very_long_integer_does_not_crash_domain_guard():
    task=get_task('prob-h-oczekiwana-liczba-prob')
    score,detail=_evaluate(task,task.solution+' Mediana wynosi '+('9'*5000)+'.')
    assert effective_score(score)==0,detail


def test_untrusted_very_long_bigint_does_not_crash_nullish_guard():
    text='?? dla null i undefined, || dla falsy. 0n ?? '+('9'*5000)+'n, 0n || '+('9'*5000)+'n.'
    score,detail=_evaluate(get_task('js-nullish'),text)
    assert effective_score(score)==0,detail


def test_msbuild_config_accepts_reversed_equality_and_inverse_conditions():
    task=get_task('msbuild-config')
    reverse=task.solution.replace("'$(Configuration)' == 'Debug'", "'Debug' == '$(Configuration)'").replace("'$(Configuration)' == 'Release'", "'Release' == '$(Configuration)'")
    inverse=task.solution.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)' != 'Release'").replace("'$(Configuration)' == 'Release'", "'$(Configuration)' != 'Debug'")
    for answer in (reverse,inverse):
        score,detail=_evaluate(task,answer)
        assert score==1,detail


def test_msbuild_config_mismatched_condition_quotes_do_not_pass():
    task=get_task('msbuild-config')
    bad=task.solution.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)&quot; == 'Debug'")
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('invalid',[
 '<Choose/>',
 '<Choose><Otherwise/></Choose>',
 '<Choose><Otherwise/><Otherwise/></Choose>',
 '<Choose><Otherwise/><When Condition="\'$(Configuration)\' == \'Debug\'"/></Choose>',
 '<Choose><When Condition="\'$(Configuration)\' == \'Debug\'"/><Otherwise Condition="\'x\'==\'x\'"/></Choose>',
])
def test_msbuild_config_rejects_malformed_choose_even_if_properties_are_correct(invalid):
    task=get_task('msbuild-config')
    bad=task.solution.replace('</Project>',invalid+'</Project>')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_msbuild_choose_structure_checked_in_unreachable_branch():
    task=get_task('msbuild-config')
    extra='''<Choose><When Condition="'$(Configuration)' == 'Debug'"/><When Condition="'$(Configuration)' == 'Debug'"><Choose/></When></Choose>'''
    bad=task.solution.replace('</Project>',extra+'</Project>')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_product_variance_requires_squared_means():
    task=get_task('prob-v-wariancja-iloczynu')
    bad=task.solution.replace(')^2',')')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_product_variance_square_with_bracket_notation():
    answer='Var(XY)=36+4*E[Y]**2+9*E[X]**2. Same wariancje nie wyznaczają wyniku; dla średnich równych zero daje 36.'
    score,detail=_evaluate(get_task('prob-v-wariancja-iloczynu'),answer)
    assert score==1,detail


def test_conditional_zero_mass_wrong_but_unconditional_zero_is_allowed():
    task=get_task('prob-u-oczekiwanie-warunkowe')
    bad=task.solution+' W warunkowym rozkładzie P(X=0|X>=1)=0.3.'
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    good=task.solution+' Przed warunkowaniem P(X=0)=0.5; po nim P(X=0|X>=1)=0.'
    score,detail=_evaluate(task,good)
    assert score==1,detail


def test_independent_two_point_distribution_confirms_squared_mean_formula():
    import itertools
    samples=[(x,y) for x,y in itertools.product((-1,3),(-1,5))]
    mean_x=sum(x for x,_ in samples)/4
    mean_y=sum(y for _,y in samples)/4
    mean_xy=sum(x*y for x,y in samples)/4
    variance_xy=sum((x*y-mean_xy)**2 for x,y in samples)/4
    assert (mean_x,mean_y,mean_xy,variance_xy)==(1,2,2,61)
    assert variance_xy == 36+4*mean_y**2+9*mean_x**2
    assert variance_xy != 36+4*mean_y+9*mean_x

@pytest.mark.parametrize('answer',[
 'SIGTERM nie można go przechwycić ani obsłużyć. SIGKILL nie można przechwycić i zabija natychmiast. Cierpią zasoby.',
 'SIGTERM nie da się przechwycić i służy do zakończenia. SIGKILL nie można przechwycić i zabija natychmiast. Cierpią zasoby.',
])
def test_sigterm_cannot_be_described_as_unobservable(answer):
    score,detail=_evaluate(get_task('linux-procesy'),answer)
    assert effective_score(score)==0,detail


def test_sigterm_sigkill_contrast_in_same_sentence():
    answer='SIGTERM można przechwycić i posprzątać, a SIGKILL nie można przechwycić i zabija natychmiast; mogą pozostać zasoby.'
    score,detail=_evaluate(get_task('linux-procesy'),answer)
    assert score==1,detail


def test_sigterm_handler_and_sigkill_independent_posix_process():
    import os, signal, subprocess, sys
    if os.name != 'posix':
        pytest.skip('świadek sygnałów wymaga POSIX')
    program='''import signal,sys,time
def handle(sig,frame):
    print("HANDLED", flush=True)
    sys.exit(0)
signal.signal(signal.SIGTERM,handle)
print("READY",flush=True)
while True: time.sleep(1)
'''
    for sig, expected_code, expected_text in ((signal.SIGTERM,0,'HANDLED'),(signal.SIGKILL,-signal.SIGKILL,'')):
        proc=subprocess.Popen([sys.executable,'-u','-c',program],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            assert proc.stdout.readline().strip()=='READY'
            proc.send_signal(sig)
            out,err=proc.communicate(timeout=5)
            assert proc.returncode==expected_code,(proc.returncode,err)
            assert out.strip()==expected_text
        finally:
            if proc.poll() is None:
                proc.kill();proc.wait(timeout=5)


def test_olap_sql_ratio_of_same_filtered_sums_is_not_company_share():
    task=get_task('olap-u-współczynnik-u-dynamiczny')
    intro='Mianownik liczymy przed filtr region, użyj CTE bez filtra i nie 100%. SQL:\n'
    bad=intro+"```sql\nSELECT 100.0 * SUM(kwota) / SUM(kwota) AS udzial FROM sprzedaz WHERE region = 'PL';\n```"
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    good=intro+"```sql\nWITH t AS (SELECT region, kwota, SUM(kwota) OVER () calosc FROM sprzedaz) SELECT 100.0 * SUM(kwota) / MAX(calosc) FROM t WHERE region='PL';\n```"
    score,detail=_evaluate(task,good)
    assert score==1,detail


def test_sqlite_demonstrates_filtered_sum_ratio_vs_company_share():
    import sqlite3
    db=sqlite3.connect(':memory:')
    db.execute('create table sales(region text, amount real)')
    db.executemany('insert into sales values (?,?)',[('PL',100),('US',300)])
    wrong=db.execute("select 100.0*sum(amount)/sum(amount) from sales where region='PL'").fetchone()[0]
    correct=db.execute("with t as (select region,amount,sum(amount) over () total from sales) select 100.0*sum(amount)/max(total) from t where region='PL'").fetchone()[0]
    assert wrong==100 and correct==25

@pytest.mark.parametrize('code',['1','FAILURE'])
def test_systemd_restart_blocking_failure_status_is_not_on_failure(code):
    task=get_task('linux-systemd')
    bad=task.solution.replace('Restart=on-failure',f'Restart=on-failure\nRestartPreventExitStatus={code}')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    reset=bad.replace(f'RestartPreventExitStatus={code}',f'RestartPreventExitStatus={code}\nRestartPreventExitStatus=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail

@pytest.mark.parametrize('claim',[
 'Grupa może zapisywać plik.',
 'Inni mogą czytać plik.',
 'Właściciel może uruchamiać plik.',
])
def test_chmod_explicit_conflicting_permission_is_capped(claim):
    task=get_task('linux-chmod')
    score,detail=_evaluate(task,task.solution+' '+claim)
    assert effective_score(score)==0,detail


def test_chmod_negating_wrong_permission_is_not_contradiction():
    task=get_task('linux-chmod')
    score,detail=_evaluate(task,task.solution+' Grupa nie może zapisywać pliku.')
    assert score==1,detail


def test_structured_clone_does_not_clone_functions():
    task=get_task('js-json-clone')
    bad='JSON gubi undefined, funkcje i Date. structuredClone kopiuje również funkcje.'
    good='JSON gubi undefined, funkcje i Date. structuredClone nie kopiuje funkcji.'
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,good)
    assert score==1,detail


def test_structured_clone_function_throws_in_real_node():
    import shutil,subprocess
    if not shutil.which('node'):
        pytest.skip('brak Node')
    p=subprocess.run(['node','-e',"try { structuredClone({fn:()=>{}}); process.exit(2); } catch(e) {console.log(e.name)}"],capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.strip()=='DataCloneError'

@pytest.mark.parametrize('fmt',["%Y-%m-%dT%H:%M:%S.000Z","%Y-%m-%dT%H:%M:%S.%3NZ"])
def test_s3_direct_truncation_can_miss_strictly_older_objects(fmt):
    reference=get_task('aws-cli-s3').solution
    aws_line=reference.splitlines()[-1]
    old="cutoff=$(date -u -d '30 days ago' +'"+fmt+"')\n"+aws_line
    score,detail=_evaluate(get_task('aws-cli-s3'),old)
    assert effective_score(score)==0,detail


def test_negated_clone_claims_are_not_inverted():
    task=get_task('js-json-clone')
    for ending in ('structuredClone nie jest gorsze.', 'structuredClone nie zawsze kopiuje funkcje.'):
        score,detail=_evaluate(task,'JSON gubi undefined, funkcje i Date. '+ending)
        assert score==1,detail
    score,detail=_evaluate(task,'JSON gubi undefined, funkcje i Date. structuredClone jest gorsze.')
    assert effective_score(score)==0,detail
