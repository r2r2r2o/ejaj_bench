import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

def test_original_reference_and_prompt():
 t=get_task('rx-flagi')
 assert _evaluate(t,answers['rx-flagi'])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_wrong_placement_and_negation():
 t=get_task('rx-flagi')
 wrong=answers['rx-flagi'].replace('MULTILINE','TEMP').replace('DOTALL','MULTILINE').replace('TEMP','DOTALL')
 assert _evaluate(t,wrong)[0]<2/3
 assert _evaluate(t,answers['rx-flagi'].replace('IGNORECASE pomija','IGNORECASE nie pomija'))[0]<2/3
