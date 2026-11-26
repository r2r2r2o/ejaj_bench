"""test_1517_jq_worker_failure_after_health_is_infrastructure — wyodrębnione z tests/test_shard08_jq_infra_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.client import LLMError
from localbench.tasks import get_task
import pytest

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

