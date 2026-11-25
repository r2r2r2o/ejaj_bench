"""Awaria workera po poprawnym health-check nie jest błędem modelu."""
import pytest
from localbench.tasks import get_task
from localbench.client import LLMError


def test_jq_worker_failure_after_health_is_infrastructure(monkeypatch):
 evaluator=get_task('cli-jq').evaluator
 cells=dict(zip(evaluator.__code__.co_freevars,evaluator.__closure__))
 cell=cells['run_bash_sandboxed'];calls=[]
 def fake(script,*args,**kwargs):
  calls.append(script)
  if script=='jq --version':return 1.,'ok'
  return 0.,'POMINIĘTO: INFRASTRUKTURA: worker unavailable'
 monkeypatch.setattr(cell,'cell_contents',fake)
 with pytest.raises(LLMError,match='INFRASTRUKTURA'):
  evaluator("jq -r '.' data.json",'')
 assert calls[0]=='jq --version' and len(calls)>1
