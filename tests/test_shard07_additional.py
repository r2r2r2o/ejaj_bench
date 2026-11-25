"""Shard 07: syntetyczne regresje, nie oryginalne payloady raportu."""
import shutil
import subprocess

import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task


@pytest.mark.skipif(not shutil.which('node'), reason='brak Node')
@pytest.mark.parametrize('key', ['js-array-metody', 'js-flatten', 'js-debounce'])
def test_js_reference(key):
    task = get_task(key)
    score, detail = _evaluate(task, task.solution)
    assert score == 1.0, detail


@pytest.mark.skipif(not shutil.which('node'), reason='brak Node')
@pytest.mark.parametrize('key,answer', [
    ('js-array-metody', "export function groupBy(a,k){return {a:[{},{}],b:[{}]}}"),
    ('js-array-metody', "function groupBy(a,k){return a.reduce((x,e)=>((x[e[k]]??=[]).push(e),x),Object.create(null))}"),
    ('js-array-metody', "export function groupBy(a,k){return a.reduce((x,e)=>((x[e[k]]??=[]).push(e),x),{})}"),
    ('js-flatten', "export function flatten(a,d=1){return a.flat(d===2?1:d)}"),
    ('js-debounce', "export function debounce(fn,ms){let t;return (...a)=>{if(!t)t=setTimeout(()=>{t=null;fn(...a)},ms)}}"),
])
def test_js_rejects_synthetic_bad_answers(key, answer):
    score, detail = _evaluate(get_task(key), answer)
    assert score == 0.0, detail


@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('awk'), reason='brak Bash/awk')
def test_csv_reference_negative_amounts(tmp_path):
    (tmp_path / 'data.csv').write_text('id,nazwa,kwota\na,A,-9\nb,B,-2\nc,C,-4\n')
    cmd = get_task('linux-bash-real-sum').solution
    result = subprocess.run(['bash', '-c', cmd], cwd=tmp_path, capture_output=True, text=True, check=True)
    assert result.stdout == 'SUMA: -15.00\nMAX: b\n'


@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('find'), reason='brak Bash/find')
def test_count_reference_newline_filename(tmp_path):
    (tmp_path / 'one\ntwo.log').touch()
    (tmp_path / 'ordinary.log').touch()
    command = "find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c"
    assert command in get_task('linux-xargs').solution
    result = subprocess.run(['bash', '-c', command], cwd=tmp_path, capture_output=True, text=True, check=True)
    assert int(result.stdout) == 2


@pytest.mark.skipif(not shutil.which('bash') or not shutil.which('awk'), reason='brak Bash/awk')
def test_ip_reference_output_shape(tmp_path):
    (tmp_path / 'access.log').write_text('1.2.3.4 a\n1.2.3.4 b\n5.6.7.8 c\n')
    cmd = get_task('linux-potok').solution
    out = subprocess.run(['bash', '-c', cmd], cwd=tmp_path, capture_output=True, text=True, check=True).stdout
    assert out == '1.2.3.4 2\n5.6.7.8 1\n'

@pytest.mark.parametrize('key', ['linux-bash-real-sum', 'linux-bash-real-rename', 'linux-bash-real-parse'])
def test_bash_new_fixtures_accept_references(key):
    task = get_task(key)
    score, detail = _evaluate(task, task.solution)
    assert score == 1, detail

@pytest.mark.parametrize('key,script', [
    ('linux-bash-real-sum', "awk -F, 'NR>1{s+=$3;if($3>m){m=$3;id=$1}} END{printf \"SUMA: %.2f\\nMAX: %s\\n\",s,id}' data.csv"),
    ('linux-bash-real-rename', 'for f in raport-*.txt; do d=${f#raport-}; cp "$f" "${d%.txt}-raport.txt"; done'),
    ('linux-bash-real-parse', "awk '{print $3}' app.log | sort | uniq -c | sort -n | awk '{print $2, $1}'"),
])
def test_bash_synthetic_bad_solutions_do_not_get_full_credit(key, script):
    score, detail = _evaluate(get_task(key), script)
    assert score < 1, detail

@pytest.mark.parametrize('key', ['linux-potok','linux-grep-rygory','linux-grep-c','linux-awk-sum','linux-systemd','msbuild-config','msbuild-target','msbuild-dotnet-cli'])
def test_new_targeted_reference(key):
    t = get_task(key)
    score, detail = _evaluate(t, t.solution)
    assert score == 1, detail

@pytest.mark.parametrize('key,answer', [
 ('linux-potok', "awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5"),
 ('linux-grep-rygory', 'grep -i -B 2 ERROR app.log'),
 ('linux-grep-c', "grep -c ERROR app.log # ^ = początek linii"),
 ('linux-awk-sum', '''awk -F';' 'NR>1{s+=$2} END{printf "SUMA: %.2f\\n",s}' sales.csv'''),
 ('linux-systemd', '[Service]\nExecStart=/bin/false\nUser=root\nRestart=always\nMemoryMax=2M'),
 ('msbuild-target', '<Target Name="Inny" BeforeTargets="Build"><Message Importance="low" Text="$(Configuration)" /></Target>'),
 ('msbuild-dotnet-cli', 'dotnet new console -o app\ndotnet add app package Other --version 9\ndotnet build app -c Debug\ndotnet test app'),
])
def test_targeted_bad_synthetic_answers(key, answer):
    score, detail = _evaluate(get_task(key), answer)
    assert score < 1, detail


def test_msbuild_config_reordered_xml():
    answer = '''<Project><PropertyGroup Condition="'$(Configuration)' == 'Release'"><DebugType>none</DebugType><Optimize>true</Optimize></PropertyGroup><PropertyGroup Condition="'$(Configuration)' == 'Debug'"><Optimize>false</Optimize><DefineConstants>TRACE;DEBUG</DefineConstants></PropertyGroup></Project>'''
    score, detail = _evaluate(get_task('msbuild-config'), answer)
    assert score == 1, detail


def test_bash_missing_interpreter_is_infrastructure(monkeypatch):
    import subprocess
    from localbench import sandbox
    from localbench.quality import LLMError
    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'worker_run', lambda *a, **kw: subprocess.CompletedProcess(a[0], 1, '', 'COM+ launch error'))
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(get_task('linux-bash-real-rename'), 'echo OK')

@pytest.mark.parametrize('key', ['linux-xargs','linux-chmod','linux-procesy','linux-ps-stdout','js-closure','js-async-await','js-nullish','js-json-clone'])
def test_shard07_text_references(key):
    task=get_task(key)
    score, detail=_evaluate(task,task.solution)
    assert score==1, detail

@pytest.mark.parametrize('key,answer', [
 ('linux-chmod','640: u: r--, g: rw-, o: ---. Binarnie 110 100 000.'),
 ('linux-procesy','-15 SIGTERM zabija natychmiast i nie można przechwycić. -9 SIGKILL prosi proces i można przechwycić. Locki i zasoby.'),
 ('linux-ps-stdout','>: dopisuje do pliku; >>: nadpisuje plik; 2>: stderr; 2>&1: stdout kieruje do stderr; $?: kod ostatniego polecenia'),
])
def test_shell_roles_are_not_bag_of_words(key,answer):
    score,detail=_evaluate(get_task(key),answer)
    assert score<1,detail


def test_nullish_and_clone_do_not_require_zero_or_cycles():
    answer="?? wybiera prawą stronę tylko dla null lub undefined; || dla każdej wartości falsy. false ?? 3 daje false, false || 3 daje 3."
    assert _evaluate(get_task('js-nullish'),answer)[0]==1
    assert _evaluate(get_task('js-json-clone'),'JSON gubi undefined, funkcje i zmienia Date. Lepsze structuredClone.')[0]==1


def test_xargs_exec_alternative_without_print0():
    a="Nazwy ze spacjami i nowej linii psują rozdzielanie. `find . -type f -name '*.txt' -exec rm -- {} +`; `find . -maxdepth 1 -type f -name '*.log' -printf x | wc -c`."
    assert _evaluate(get_task('linux-xargs'),a)[0]==1

@pytest.mark.parametrize('key', ['prob-u-oczekiwanie-warunkowe','prob-v-korelacja-trzech-zmiennych','prob-v-wariancja-iloczynu'])
def test_probability_references(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_conditional_distribution_binds_values_to_outcomes():
    task=get_task('prob-u-oczekiwanie-warunkowe')
    a='Warunkowanie: P(1)=0,4 oraz P(2)=0,6. E=1,4.'
    score,detail=_evaluate(task,a)
    assert score<1, detail


def test_msbuild_infrastructure_failure_not_model_grade(monkeypatch):
    # No SDK invocation is implied by a syntactic XML test.
    task=get_task('msbuild-config')
    assert not getattr(task.evaluator,'requires_exec',False)

@pytest.mark.parametrize('key', ['aws-cli-s3','aws-cli-cloudwatch','aws-lambda-limit'])
def test_aws_references_match_bounded_static_checks(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail

@pytest.mark.parametrize('key,answer', [
 ('aws-cli-s3', 'aws s3api list-objects-v2 --bucket acme-logs --prefix wrong --query Contents --output text > stare.txt'),
 ('aws-cli-cloudwatch', 'aws logs start-query --log-group-name /aws/lambda/api --start-time 0 --end-time 1 --query-string "filter level=ERROR | stats count(*) by endpoint" --query queryId --output text'),
 ('aws-lambda-limit','Asynchroniczne SQS i polling. Nie podnoś timeout.'),
])
def test_aws_missing_contract_does_not_get_full_credit(key, answer):
    score,detail=_evaluate(get_task(key),answer)
    assert score<1,detail


def test_trusted_aws_reference_shell_arguments_offline(tmp_path):
    import json, os, time
    fake=tmp_path/'aws'
    fake.write_text('''#!/usr/bin/env python3
import sys, json, os
with open(os.environ['FAKE_LOG'], 'a') as f: f.write(json.dumps(sys.argv[1:])+'\\n')
a=sys.argv[1:]
if a[:2]==['logs','start-query']: print('id-123')
elif a[:2]==['logs','get-query-results']:
 print('Complete' if a[a.index('--query')+1]=='status' else '[]')
else: print('key1')
''')
    fake.chmod(0o755)
    env={**os.environ, 'PATH':str(tmp_path)+os.pathsep+os.environ['PATH'], 'FAKE_LOG':str(tmp_path/'calls.jsonl')}
    now=time.time()
    for key in ('aws-cli-s3','aws-cli-cloudwatch'):
        p=subprocess.run(['bash','-c',get_task(key).solution], cwd=tmp_path, env=env, capture_output=True,text=True,timeout=10)
        assert p.returncode==0,p.stderr
    calls=[json.loads(x) for x in (tmp_path/'calls.jsonl').read_text().splitlines()]
    s3=calls[0]; query=s3[s3.index('--query')+1]
    assert query.startswith('not_null(Contents, `[]`)[?LastModified<`"') and query.endswith('"`].Key')
    assert (tmp_path/'stare.txt').read_text()=='key1\n'
    cloud=calls[1]; start=int(cloud[cloud.index('--start-time')+1]); end=int(cloud[cloud.index('--end-time')+1])
    assert end-start==900 and abs(end-now)<10
    assert calls[2][:2]==['logs','get-query-results'] and calls[3][:2]==['logs','get-query-results']
    assert calls[3][calls[3].index('--query')+1]=='results'


def test_probabilities_independent_math_witnesses():
    import math
    n=10000; p=1/6; k=1320
    terms=[math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*math.log(p)+(n-i)*math.log1p(-p) for i in range(k+1)]
    maxlog=max(terms)
    tail=math.exp(maxlog)*sum(math.exp(x-maxlog) for x in terms)
    assert tail < 1e-20
    assert 1-(5/6)**3 < .5 < 1-(5/6)**4
    assert abs((0.9*1+0.1*31)-4)<1e-12
    assert 1/52 < 1/43 < 1/42
    # X=U,Y=2U,Z=-3U gives sum zero; Z=3U gives variance 36.
    assert sum([1,2,-3])**2==0 and sum([1,2,3])**2==36


def test_sqlite_null_window_history_and_time_grain():
    import sqlite3
    c=sqlite3.connect(':memory:')
    c.executescript('''
    CREATE TABLE sales(region TEXT, amount INT);
    INSERT INTO sales VALUES (NULL,7),('A',3);
    CREATE TABLE balances(d TEXT, v INT);
    INSERT INTO balances VALUES ('2026-01-01',1),('2026-01-02',1),('2026-02-01',10);
    CREATE TABLE dim(sk INT, region TEXT); INSERT INTO dim VALUES (1,'old'),(2,'new');
    CREATE TABLE facts(dim_sk INT, amount INT); INSERT INTO facts VALUES(1,7);
    ''')
    assert c.execute('SELECT SUM(amount) FROM sales').fetchone()[0]==10
    assert sum(x[0] for x in c.execute('SELECT SUM(amount) FROM sales GROUP BY region'))==10
    naive=c.execute("SELECT SUM(amount)*1.0 / SUM(SUM(amount)) OVER () FROM sales WHERE region='A' GROUP BY region").fetchone()[0]
    correct=c.execute("WITH totals AS (SELECT region,SUM(amount) AS v FROM sales GROUP BY region), t AS (SELECT region,v,SUM(v) OVER() AS total FROM totals) SELECT v*1.0/total FROM t WHERE region='A'").fetchone()[0]
    assert naive==1 and correct==0.3
    daily=c.execute('SELECT AVG(v) FROM balances').fetchone()[0]
    monthly=c.execute("SELECT AVG(v) FROM balances WHERE d IN (SELECT MAX(d) FROM balances GROUP BY substr(d,1,7))").fetchone()[0]
    assert daily==4 and monthly==5.5
    assert c.execute('SELECT dim.region FROM facts JOIN dim ON facts.dim_sk=dim.sk').fetchone()[0]=='old'


def test_new_domain_rubrics_accept_references():
    from localbench.tasks._shard07_domain import RUBRICS
    for key in RUBRICS:
        task=get_task(key)
        score,detail=_evaluate(task,task.solution)
        assert score==1,(key,detail)


def test_known_wrong_domain_claims_not_full():
    cases={
      'nuget-h-transitive-a-pin':'NuGet stosuje najwyższą wersję w grafie 2.0; bezpośredni 1.0 nie przypina. NU1605 i kompatybilność.',
      'olap-h-rollup-vs-cube':'ROLLUP daje 3 zestawy (a,b), (a). CUBE daje 4 zestawy (a,b), (a), (b). Liczba wierszy zależy od danych. Razem daje to 5 grup.',
      'nhibernate-h-sesja-a-lazy':'Lazy kolekcja, sesja zamknięta. Fetch, DTO i Hibernate.Initialize(kolekcja).',
    }
    for key,answer in cases.items():
        score,detail=_evaluate(get_task(key),answer)
        assert score<1,(key,detail)

@pytest.mark.parametrize('key',['js-async-await','msbuild-directory-build','nuget-h-transitive-a-pin','aws-v-sqs-widocznosc','nhibernate-h-sesja-a-lazy'])
def test_exact_prompt_echo_is_not_an_answer(key):
    task=get_task(key)
    assert _evaluate(task,task.prompt)[0]==0


def test_parseint_wrong_claim_is_not_full():
    a="sort porównuje stringi. sort((a,b) => a - b). parseInt('08') daje 0 z powodu radix 10."
    assert _evaluate(get_task('js-pulapka-parseint'),a)[0]<1


def test_loose_equality_universal_numeric_conversion_is_capped():
    task=get_task('js-v-null-a-undefined')
    assert _evaluate(task,task.solution)[0]==1
    wrong="null i undefined: x == null. Dla pozostałych przypadków == sprowadza oba argumenty do liczby, np. '' == 0."
    assert _evaluate(task,wrong)[0]<1


def test_redirect_direction_independent_of_other_points():
    task=get_task('linux-ps-stdout')
    bad=task.solution.replace('kieruje stderr tam, gdzie obecnie stdout', 'kieruje stdout do stderr')
    assert _evaluate(task,bad)[0]<1


def test_rename_copy_does_not_pass_effective_threshold():
    from localbench.scoring import effective_score
    answer='for f in raport-*.txt; do d=${f#raport-}; cp "$f" "${d%.txt}-raport.txt"; done'
    score,detail=_evaluate(get_task('linux-bash-real-rename'),answer)
    assert effective_score(score)==0,detail


def test_incorrect_critical_role_does_not_pass_effective_threshold():
    from localbench.scoring import effective_score
    task=get_task('linux-ps-stdout')
    bad=task.solution.replace('kieruje stderr tam, gdzie obecnie stdout', 'kieruje stdout do stderr')
    assert effective_score(_evaluate(task,bad)[0])==0
    task=get_task('linux-systemd')
    assert effective_score(_evaluate(task,task.solution.replace('User=app','User=root'))[0])==0


def test_nul_delimited_mapfile_preserves_special_filenames(tmp_path):
    for name in ('line\nbreak.txt','space name.txt','--odd.txt'):
        (tmp_path/name).touch()
    script="mapfile -d '' -t arr < <(find . -maxdepth 1 -type f -print0); printf '%s\\0' \"${arr[@]}\""
    p=subprocess.run(['bash','-c',script],cwd=tmp_path,capture_output=True,check=True)
    assert set(p.stdout.split(b'\0')[:-1])=={b'./line\nbreak.txt',b'./space name.txt',b'./--odd.txt'}


def test_covariance_can_cancel_without_being_zero():
    import itertools, math
    points=[(u,2*u,-2*u/3+math.sqrt(77)*v/3) for u,v in itertools.product((-1,1),repeat=2)]
    cov=lambda i,j: sum(p[i]*p[j] for p in points)/len(points)
    assert [round(cov(i,i),8) for i in range(3)]==[1,4,9]
    assert abs(sum(cov(i,j) for i,j in ((0,1),(0,2),(1,2))))<1e-12
    assert cov(0,1)!=0 and abs(sum(sum(p)**2 for p in points)/4-14)<1e-12


def test_envelope_equal_posterior_is_possible():
    # X = 50/100 uniformly, random envelope. After seeing 100, two equally
    # likely worlds remain: (100,50) and (100,200).
    worlds=[(50,100),(100,50),(100,200),(200,100)]
    others=[other for seen,other in worlds if seen==100]
    assert sorted(others)==[50,200] and sum(others)/len(others)==125


def test_debounce_module_may_capture_global_timers_before_first_call():
    answer='const st=globalThis.setTimeout, ct=globalThis.clearTimeout; export function debounce(fn,ms){let t;return (...args)=>{ct(t);t=st(()=>fn(...args),ms)}}'
    score,detail=_evaluate(get_task('js-debounce'),answer)
    assert score==1,detail


def test_product_variance_binds_coefficients_to_other_mean():
    from localbench.scoring import effective_score
    task=get_task('prob-v-wariancja-iloczynu')
    bad=task.solution.replace('4(E Y)^2+9(E X)^2','4(E X)^2+9(E Y)^2')
    assert effective_score(_evaluate(task,bad)[0])==0


def test_s3_two_causes_do_not_require_authorization_claim():
    answer='S3 ma strong consistency. Powodem może być inny prefiks lub inny bucket. Sprawdź HeadObject.'
    assert _evaluate(get_task('aws-v-s3-spójność'),answer)[0]==1
