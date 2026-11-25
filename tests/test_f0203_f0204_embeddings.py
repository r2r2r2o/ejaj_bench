"""F0203/F0204: dopuszczenie parafrazy nie zdejmuje wymogu wzoru."""
import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())

def test_original_independent_answer_reference_and_prompt():
 t=get_task('llm-embeddingi')
 assert _evaluate(t,answers['llm-embeddingi'])[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_no_formula_and_wrong_denominator_and_wrong_semantics():
 t=get_task('llm-embeddingi')
 assert _evaluate(t,t.solution.split('cos(a,b)')[0])[0]<2/3
 answer=answers['llm-embeddingi']
 assert _evaluate(t,answer.replace('||a||·||b||','||a||+||b||'))[0]<2/3
 assert _evaluate(t,answer+' Kosinus jest wrażliwy na skalę.')[0]<2/3
