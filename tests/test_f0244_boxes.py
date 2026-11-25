import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY='rozum-h-trzy-pudelka-etykiety'
answers=json.loads((Path(__file__).parent/'f0244_logic_original_answers.json').read_text())

def test_original_current_reference_and_prompt():
 t=get_task(KEY)
 assert _evaluate(t,answers[KEY])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_bad_branch_and_missing_symmetry():
 t=get_task(KEY);answer=answers[KEY]
 assert _evaluate(t,answer.replace('Jabłko oznacza same jabłka','Jabłko oznacza same gruszki'))[0]<2/3
 assert _evaluate(t,answer.replace('pudełko gruszki ma wtedy mieszankę','pudełko gruszki ma wtedy same gruszki'))[0]<2/3
 assert _evaluate(t,answer.split('Dla wylosowanej')[0])[0]<2/3
