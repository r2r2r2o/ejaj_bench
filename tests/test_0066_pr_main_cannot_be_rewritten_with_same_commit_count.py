"""test_0066_pr_main_cannot_be_rewritten_with_same_commit_count — wyodrębnione z tests/test_audit_git_original.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import os
import subprocess
import localbench.sandbox as sandbox
import pytest

@pytest.fixture
def trusted_git_adapter(monkeypatch):
    monkeypatch.setattr(sandbox,'require_host_isolation',lambda:None)
    def run(argv, cwd, timeout, env, **kw):
        return subprocess.run(argv,cwd=cwd,env={**os.environ,**env,'PATH':os.defpath},capture_output=True,text=True,timeout=timeout)
    monkeypatch.setattr(sandbox,'worker_run',run)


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

