import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

cases=json.loads((Path(__file__).parent/'f0205_f0268_original_answers.json').read_text())

def test_original_routing_diagnosis():
 case=cases['F0205'][0];task=get_task(case['key'])
 assert _evaluate(task,case['answer'])[0]==1
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,task.prompt)[0]<.5
 assert _evaluate(task,'Model może mieć problem z rozpoznaniem intencji. Dodaj router.')[0]<2/3

@pytest.mark.parametrize('case',cases['F0268'],ids=lambda c:c['label'])
def test_original_english_quantifiers(case):
 score=_evaluate(get_task(case['key']),case['answer'])[0]
 assert score==(1 if 'valid' in case['label'] else 0)

def test_reference_and_mismatched_nouns():
 task=get_task('en-v-much-many')
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,task.prompt)[0]<.5
 bad='I have many time and much friends, so I only made several calls but spent a lot of money. Time and money are uncountable; friends and calls are countable.'
 assert _evaluate(task,bad)[0]==0
