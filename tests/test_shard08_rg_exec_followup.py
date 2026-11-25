"""Ripgrep ma worker, losowe fixture i jawne błędy infrastruktury."""
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.client import LLMError
from localbench.scoring import effective_score
from localbench.tasks import _shard08_rg

HAS_RG=any(Path(p).is_file() for p in ('/usr/local/bin/rg','/usr/bin/rg','/bin/rg'))

@pytest.mark.skipif(not HAS_RG,reason='rg niedostępne w PATH workera')
def test_reference_and_dead_commands():
 t=get_task('cli-grep-ripgrep');assert _evaluate(t,t.solution)[0]==1
 bad='if false; then\n'+t.solution+'\nfi'
 assert effective_score(_evaluate(t,bad)[0])==0
 assert _evaluate(t,t.solution.replace('\n','; '))[0]==1

@pytest.mark.skipif(not HAS_RG,reason='rg niedostępne w PATH workera')
@pytest.mark.parametrize('old,new',[
 ('--count-matches','--count'),
 ("-g '!**/venv/**'", "-g '**/venv/**'"),
])
def test_wrong_commands_rejected(old,new):
 t=get_task('cli-grep-ripgrep');bad=t.solution.replace(old,new)
 assert effective_score(_evaluate(t,bad)[0])==0


def test_absent_rg_is_infrastructure_not_model_error(monkeypatch):
 monkeypatch.setattr(_shard08_rg,'run_bash_sandboxed',lambda *a,**k:(0.,'unavailable'))
 with pytest.raises(LLMError,match='INFRASTRUKTURA'):
  _shard08_rg.evaluator('rg a\nrg b')
