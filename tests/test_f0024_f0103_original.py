import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

cases=json.loads((Path(__file__).parent/'f0024_f0103_original_answers.json').read_text())
@pytest.mark.parametrize('case',cases,ids=lambda c:c['finding']+'-'+c['label'])
def test_original_and_reference(case):
 t=get_task(case['key'])
 score,_=_evaluate(t,case['answer'])
 assert score==case['score']
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

def test_rounding_half_up_may_be_mentioned_after_result():
 t=get_task('mat-zaokraglanie')
 assert _evaluate(t,'Wynik to 2.67, ponieważ float jest binarny. Decimal z ROUND_HALF_UP daje 2.68.')[0]==1
