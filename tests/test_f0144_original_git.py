"""Wykonanie wyłącznie ściśle znanych poleceń z raportu w repozytoriach tymczasowych.

Subprocess adapter omija izolację WYŁĄCZNIE w tym teście: nie uruchamiać go na
niezaufanych odpowiedziach. Nie jest to walidacja izolacji ani platformy Windows.
"""
import json
import os
import subprocess
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
import localbench.sandbox as sandbox
CASES=json.loads((Path(__file__).parent/'f0144_original.json').read_text())

@pytest.fixture
def trusted_git_adapter(monkeypatch):
    monkeypatch.setattr(sandbox,'require_host_isolation',lambda:None)
    def run(argv, cwd, timeout, env, **kw):
        return subprocess.run(argv,cwd=cwd,env={**os.environ,**env,'PATH':os.defpath},capture_output=True,text=True,timeout=timeout)
    monkeypatch.setattr(sandbox,'worker_run',run)

@pytest.mark.parametrize('case',CASES,ids=lambda x:x['key'])
def test_original_is_below_threshold_and_reference_passes(case,trusted_git_adapter):
    task=get_task(case['key'])
    bad=_evaluate(task,case['answer'])
    good=_evaluate(task,'```bash\n'+task.solution+'\n```')
    assert bad[0]<2/3, bad
    assert good[0]==1, good

def test_pr_main_cannot_be_rewritten_with_same_commit_count(trusted_git_adapter):
    t=get_task('git-real-przygotowanie-pr')
    candidate='''git commit --amend -m "rewritten third"
git switch -c feat/raport
echo r > r.txt
git add r.txt
git commit -m "feat: raport"
echo t > t.txt
git add t.txt
git commit -m "test: raport"'''
    assert _evaluate(t,'```bash\n'+candidate+'\n```')[0]<2/3

def test_failed_command_cannot_count_as_success(trusted_git_adapter):
    t=get_task('git-real-tag')
    candidate=t.solution+'\ngit status --not-a-real-option'
    assert _evaluate(t,'```bash\n'+candidate+'\n```')[0]<2/3
