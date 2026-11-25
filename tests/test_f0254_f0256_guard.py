"""Regresje oryginalnych payloadów; straż obejmuje ograniczone zwroty."""
import json
from pathlib import Path
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.tasks._review_semantic_guard import guard

payload=json.loads((Path(__file__).parent/'f0254_0256_original_answers.json').read_text())
KEYS={'F0254':'ds-u-indeks-a-zapytania','F0255':'ds-u-ranking-na-zywo','F0256':'ds-h-tablica-mieszajaca-kolizje'}
@pytest.mark.parametrize('fid', list(KEYS))
def test_original_bad_and_current_gold(fid):
    task=get_task(KEYS[fid])
    assert _evaluate(task,payload[fid])[0]<2/3
    assert _evaluate(task,task.solution)[0]==1
    assert _evaluate(task,task.prompt)[0]<.5

@pytest.mark.parametrize('case,wrong',[
 ('index','indeks złożony działa tylko wtedy, gdy warunek korzysta z jego prefiksu'),
 ('ranking','bufora odświeżanego okresowo'),
 ('load','po dodaniu 100 000 — 10'),
])
def test_explicitly_negated_wrong_claim_not_rejected(case,wrong):
    evaluator=guard(lambda *_:(1.0,'bazowy'),case)
    assert evaluator('Nie jest prawdą, że '+wrong)[0]==1
    assert evaluator(wrong)[0]==.5
