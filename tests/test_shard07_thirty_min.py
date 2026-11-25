"""Nowe, syntetyczne kontrprzykłady z przeglądu shardu 07."""
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task

@pytest.mark.parametrize('key,answer',[
 ('prob-u-oczekiwanie-warunkowe','Warunkowanie: P(1)=0.6, P(2)=0.4. E[X|X>=1] = 0.7. Wspominam też 1.4.'),
 ('prob-v-korelacja-trzech-zmiennych','Var(X+Y+Z)=14+2(Cov(X,Y)+Cov(X,Z)+Cov(Y,Z)). Ekstrema wynoszą 0 i 36. Gdy suma kowariancji wynosi 0 to 14. W rzeczywistości minimum 10, maksimum 100.'),
 ('prob-v-wariancja-iloczynu','Var(XY)=36+4(E Y)^2+9(E X)^2. Same wariancje nie wyznaczają wyniku, średnie zero dają 36. Ale Var(XY)=36 niezależnie od średnich.'),
 ('aws-cli-s3','# aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ 30 days ago --query LastModified<${cutoff} --output text > stare.txt\necho nothing'),
 ('aws-cli-cloudwatch','# aws logs start-query /aws/lambda/api 900 --start-time --end-time level error stats count endpoint queryId get-query-results Complete --query --output\necho nothing'),
 ('js-async-await','A, B, C, D. Synchroniczne A/B, Promise to mikrotask, setTimeout timer makrotask. Faktyczna kolejność D, C, B, A.'),
 ('js-nullish','?? dla null i undefined, || dla falsy. 0 ?? 5 = 0, 0 || 5 = 5. || zawsze zwraca prawą stronę.'),
])
def test_synthetic_contradictions_are_capped(key,answer):
    score,detail=_evaluate(get_task(key),answer)
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('key', ['prob-u-oczekiwanie-warunkowe','prob-v-korelacja-trzech-zmiennych','prob-v-wariancja-iloczynu','aws-cli-s3','aws-cli-cloudwatch','js-async-await','js-nullish'])
def test_references_survive_new_guards(key):
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_unconditional_expected_value_is_not_conditional_contradiction():
    text='Warunkowanie zmienia rozkład. P(1)=0.6; P(2)=0.4. E=1.4, a E[X]=0.7.'
    score,detail=_evaluate(get_task('prob-u-oczekiwanie-warunkowe'),text)
    assert score==1,detail


def test_aws_comment_lexer_preserves_hash_in_quotes():
    from localbench.tasks._shard07_cloud import _shell_without_comments
    assert _shell_without_comments("echo '# not a comment' # real comment\n") == "echo '# not a comment' \n"

@pytest.mark.parametrize('key', ['aws-cli-s3','aws-cli-cloudwatch'])
def test_aws_reference_after_unconditional_exit_does_not_count(key):
    task=get_task(key)
    for source in ('exit 0\n'+task.solution, 'echo '+repr(task.solution)):
        score,detail=_evaluate(task,source)
        assert effective_score(score)==0,detail


def test_aws_cloudwatch_missing_failure_handling_is_capped():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace(' || exit 1', '').replace('*) echo "Zapytanie zakończone statusem $status" >&2; exit 1 ;;','*) break ;;').replace('exit 1','exit 0')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_groupby_must_use_reduce_not_only_produce_matching_groups():
    task=get_task('js-array-metody')
    code='''```js
export function groupBy(arr,key) {
  const out=Object.create(null);
  for (const el of arr) (out[el[key]] ??= []).push(el);
  return out;
}
```'''
    score,detail=_evaluate(task,code)
    assert effective_score(score)==0,detail
    score,detail=_evaluate(task,'```js\n'+task.solution+'\n```')
    assert score==1,detail


def test_groupby_reduce_alias_captured_during_import_is_observed():
    code='''```js
const reduce = Array.prototype.reduce;
export function groupBy(arr,key) {
  return reduce.call(arr,(out,el)=>{(out[el[key]] ??= []).push(el); return out;},Object.create(null));
}
```'''
    score,detail=_evaluate(get_task('js-array-metody'),code)
    assert score==1,detail


def test_groupby_cannot_add_unrequested_groups():
    task=get_task('js-array-metody')
    bad=task.solution.replace('return arr.reduce(', 'return arr.reduce(').replace('}, Object.create(null));', '}, {extra: []});')
    score,detail=_evaluate(task,'```js\n'+bad+'\n```')
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('pair', ["0 ?? 0 = 0, 0 || 0 = 0", "' ' ?? 5 = ' ', ' ' || 5 = ' '", '0 ?? 5 = 0, false || 5 = 5'])
def test_nullish_example_really_has_same_inputs_and_different_results(pair):
    answer='?? dla null i undefined, || dla falsy. ' + pair
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('pair', ["0 ?? 5 = 0, 0 || 5 = 5", "false ?? 3 daje false, false || 3 daje 3", "'' ?? 'x' = '', '' || 'x' = 'x'"])
def test_nullish_valid_examples_remain_accepted(pair):
    answer='?? dla null i undefined, || dla falsy. ' + pair
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score==1,detail


def test_async_order_explicitly_rejected_wrong_sequence_is_not_contradiction():
    answer='Nie D, C, B, A, lecz A, B, C, D: synchronicznie A i B, następnie mikrotask Promise, na końcu timer setTimeout.'
    score,detail=_evaluate(get_task('js-async-await'),answer)
    assert score==1,detail

@pytest.mark.parametrize('answer', [
 'Nazwy ze spacjami są niebezpieczne. find . -name "*.txt" -exec rm {} +',
 'Nazwy ze spacjami są niebezpieczne. find . -name "*.log" -printf x | wc -c',
])
def test_xargs_requires_both_replacement_commands(answer):
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert effective_score(score)==0,detail


def test_xargs_reference_still_passes():
    task=get_task('linux-xargs')
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_cloudwatch_excludes_error_is_not_valid_filter():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('level="ERROR"','level!="ERROR"')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail


def test_cloudwatch_count_by_different_field_is_not_requested_aggregation():
    task=get_task('aws-cli-cloudwatch')
    bad=task.solution.replace('by endpoint', 'by host') + '\necho endpoint'
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('key,bad', [
 ('prob-h-paradoks-symulacji','Teoria p=1/6, błąd standardowy 0.0037, 9 błędów standardowych. Sprawdź kod i powtórz test. To zwykła fluktuacja i nie ma powodów do podejrzeń.'),
 ('prob-h-oczekiwana-liczba-prob','1/p=6. Mediana wynosi 4, ogon jest skosny. Mediana naprawdę wynosi 5.'),
 ('prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo','1/52 początkowo i 1/42 po 42 kartach bez asa, warunkowanie. Jednak szansa jedenastej osoby wynosi 1/52.'),
 ('probabilistyka-h-powrot-do-poczatku','Symetryczne błądzenie: prawdopodobieństwo powrotu 1. Czas nieskończony, mediana 2 kroki, ogon 1/sqrt(n). Ostatecznie oczekiwany czas to 10 kroków.'),
 ('olap-v-grupowanie-po-null','NULL GROUP BY, jedna grupa, SUM(miara) i join. GROUP BY odrzuca wszystkie wiersze z NULL wymiaru.'),
])
def test_known_contradictions_in_other_shard07_domains(key,bad):
    score,detail=_evaluate(get_task(key),bad)
    assert effective_score(score)==0,detail
    task=get_task(key)
    score,detail=_evaluate(task,task.solution)
    assert score==1,detail


def test_sqlite_group_by_null_keeps_measure_values():
    import sqlite3
    db=sqlite3.connect(':memory:')
    db.execute('create table facts(region text, amount integer)')
    db.executemany('insert into facts values (?,?)', [(None,2),(None,3),('PL',7)])
    rows=db.execute('select region, sum(amount), count(*) from facts group by region').fetchall()
    assert (None,5,2) in rows and sum(row[1] for row in rows)==12
    assert db.execute('select count(region),count(*) from facts').fetchone()==(1,3)


def test_nullish_and_eventloop_independent_node_semantics():
    import shutil,subprocess
    if not shutil.which('node'):
        pytest.skip('brak lokalnego Node')
    script="""console.log(JSON.stringify([0 ?? 0,0 || 0,' ' ?? 5,' ' || 5,0 ?? 5,0 || 5]));
console.log('A'); setTimeout(()=>console.log('D'),0); Promise.resolve().then(()=>console.log('C')); console.log('B');"""
    p=subprocess.run(['node','-e',script],capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.splitlines()==['[0,0," "," ",0,5]','A','B','C','D']


def test_rejecting_wrong_median_is_not_misread_as_wrong_claim():
    answer='Dla p=1/6, E=1/p=6. Mediana wynosi 4, a nie 5. Mediana nie wynosi 5. Długi ogon sprawia, że średnia jest większa.'
    score,detail=_evaluate(get_task('prob-h-oczekiwana-liczba-prob'),answer)
    assert score==1,detail


@pytest.mark.parametrize('success',['1','FAILURE'])
def test_systemd_false_condition_counted_success_when_configured(success):
    task=get_task('linux-systemd')
    answer=task.solution.replace('ExecStart=', f'SuccessExitStatus={success}\nExecCondition=/bin/false\nExecStart=')
    score,detail=_evaluate(task,answer)
    assert score==1,detail


def test_systemd_repeated_prestarts_append_and_empty_resets():
    task=get_task('linux-systemd')
    good=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/true\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,good)
    assert score==1,detail
    bad=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    reset=task.solution.replace('ExecStart=', 'ExecStartPre=/bin/false\nExecStartPre=\nExecStartPre=/bin/true\nExecStart=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail


def test_systemd_duplicate_execstart_without_reset_is_invalid():
    task=get_task('linux-systemd')
    bad=task.solution.replace('ExecStart=', 'ExecStart=/bin/true\nExecStart=')
    score,detail=_evaluate(task,bad)
    assert effective_score(score)==0,detail
    reset=task.solution.replace('ExecStart=', 'ExecStart=/bin/true\nExecStart=\nExecStart=')
    score,detail=_evaluate(task,reset)
    assert score==1,detail


def test_systemd_verify_repeated_prestart_and_duplicate_start(tmp_path):
    import shutil, subprocess
    executable=shutil.which('systemd-analyze')
    if not executable:
        pytest.skip('brak systemd-analyze')
    good=tmp_path/'lb-good.service'
    bad=tmp_path/'lb-bad.service'
    good.write_text('[Service]\nType=simple\nExecStartPre=/bin/true\nExecStartPre=/bin/true\nExecStart=/bin/true\n')
    bad.write_text('[Service]\nType=simple\nExecStart=/bin/true\nExecStart=/bin/true\n')
    p=subprocess.run([executable,'verify',str(good)],capture_output=True,text=True,timeout=15)
    if p.returncode and ('Failed to create' in p.stderr or 'not been booted' in p.stderr):
        pytest.skip('brak sprawnego systemd-analyze w tym środowisku')
    assert p.returncode==0,p.stderr
    p=subprocess.run([executable,'verify',str(bad)],capture_output=True,text=True,timeout=15)
    assert p.returncode!=0 and 'ExecStart' in p.stderr,p.stderr

@pytest.mark.parametrize('key,before,after', [
 ('aws-cli-s3','--bucket acme-logs','--bucket acme-logs-other'),
 ('aws-cli-s3','--prefix 2026/','--prefix 2026/other'),
 ('aws-cli-s3','--output text','--output text-other'),
 ('aws-cli-s3','> stare.txt','> stare.txt.backup'),
 ('aws-cli-cloudwatch','--log-group-name /aws/lambda/api','--log-group-name /aws/lambda/api-extra'),
])
def test_aws_exact_literal_options_not_prefix_matches(key,before,after):
    task=get_task(key)
    assert before in task.solution
    score,detail=_evaluate(task,task.solution.replace(before,after))
    assert effective_score(score)==0,detail


def test_aws_literal_quoted_options_are_accepted():
    task=get_task('aws-cli-s3')
    code=task.solution.replace('--bucket acme-logs','--bucket "acme-logs"').replace('--prefix 2026/',"--prefix '2026/'").replace('> stare.txt', '> "stare.txt"')
    score,detail=_evaluate(task,code)
    assert score==1,detail

@pytest.mark.parametrize('key,before,after', [
 ('aws-cli-s3','acme-logs','ACME-LOGS'),
 ('aws-cli-s3','stare.txt','Stare.txt'),
 ('aws-cli-s3','LastModified','lastmodified'),
 ('aws-cli-cloudwatch','/aws/lambda/api','/aws/lambda/API'),
 ('aws-cli-cloudwatch','"ERROR"','"error"'),
 ('aws-cli-cloudwatch','Complete)', 'complete)'),
])
def test_aws_case_sensitive_values_are_not_folded(key,before,after):
    task=get_task(key)
    assert before in task.solution
    score,detail=_evaluate(task,task.solution.replace(before,after))
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('redirection',['>> stare.txt','2> stare.txt','> "stare.txt".backup'])
def test_s3_requires_overwriting_stdout_at_exact_output_file(redirection):
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,task.solution.replace('> stare.txt',redirection))
    assert effective_score(score)==0,detail


def test_s3_explicit_stdout_fd_is_accepted():
    task=get_task('aws-cli-s3')
    score,detail=_evaluate(task,task.solution.replace('> stare.txt','1> stare.txt'))
    assert score==1,detail

@pytest.mark.parametrize('answer', [
 "Nazwy ze spacjami są ryzykowne. `find . -delete`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`.",
 "Nazwy ze spacjami są ryzykowne. `find . -name '*.txt' -exec rm -- {} +`; `find . -type f -printf x | wc -c`.",
 "Spacje są niebezpieczne. `find . -name '*.log' -exec rm -- {} +`; `find . -maxdepth 1 -name '*.txt' -printf x | wc -c`.",
 "Spacje są niebezpieczne. `find . -delete -name '*.txt'`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`.",
])
def test_xargs_replacements_are_scoped_to_the_correct_patterns(answer):
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert effective_score(score)==0,detail


def test_xargs_alternative_exec_semicolon_and_print0_work():
    answer = r"Nazwy ze spacjami są dzielone. `find . -name '*.txt' -exec rm -- {} \;`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`."
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score==1,detail
    answer = "Nazwy ze spacjami są dzielone. `find . -name '*.txt' -print0 | xargs -0 rm --`; `find . -maxdepth 1 -name '*.log' -printf x | wc -c`."
    score,detail=_evaluate(get_task('linux-xargs'),answer)
    assert score==1,detail


def test_xargs_reference_safe_for_newlines_and_extensions(tmp_path):
    import re,shutil,subprocess
    if not all(shutil.which(name) for name in ('bash','find','rm','wc')):
        pytest.skip('brak narzędzi Bash/find/rm/wc')
    for name in ('one\ntwo.txt','sp ace.txt','other.log','one\ntwo.log','keep.csv'):
        (tmp_path/name).write_text('fixture')
    task=get_task('linux-xargs')
    commands=re.findall(r'`([^`]+)`',task.solution)
    delete, count=commands[-2:]
    p=subprocess.run(['bash','-c',count],cwd=tmp_path,capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.strip()=='2'
    subprocess.run(['bash','-c',delete],cwd=tmp_path,capture_output=True,text=True,timeout=10,check=True)
    assert sorted(p.name for p in tmp_path.iterdir())==['keep.csv','one\ntwo.log','other.log']
