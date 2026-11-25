"""Skończone jawne tezy z audytu; nie zastępują ewaluacji semantycznej."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score
from localbench.tasks._shard08_contradictions import PATTERNS

cases=json.loads(Path('docs/audyty/shard08-adwersarialna-kontynuacja.json').read_text())

@pytest.mark.parametrize('case',cases,ids=lambda x:x['key'])
def test_explicit_false_statement_is_not_counted(case):
 t=get_task(case['key'])
 score,_=_evaluate(t,t.solution+'\n'+case['contradiction'])
 assert effective_score(score)==0

@pytest.mark.parametrize('case',[x for x in cases if x['key'] in PATTERNS],ids=lambda x:x['key'])
def test_explicit_rejection_of_the_false_statement_is_not_penalized(case):
 t=get_task(case['key'])
 score,_=_evaluate(t,t.solution+'\nNieprawda, że '+case['contradiction'])
 assert score==1
