import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

def test_original_and_current_reference():
 t=get_task('llm-moe')
 assert _evaluate(t,answers[t.key])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_missing_cpu_and_wrong_assumptions():
 t=get_task('llm-moe')
 assert _evaluate(t,answers[t.key].replace('RAM CPU','GPU'))[0]<2/3
 assert _evaluate(t,answers[t.key]+' Wszyscy eksperci są aktywni.')[0]<2/3
