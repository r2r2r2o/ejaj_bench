"""Regresje oryginalnych odpowiedzi tekstowych shard04 przez aktywny rejestr.

Wynik nie dowodzi ogólnej poprawności semantycznej ani realnych usług Git/PG/Windows.
"""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0145_f0198_original.json').read_text())
BAD_PREFIX=('omits_', 'wrong_', 'stage_', 'swapped_', 'literal_gold_', 'final_literal_gold_', 'resumed_literal_gold', 'effective_gold', 'numbered_digit_')

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original(case):
    t=get_task(case['key'])
    bad=case['label'].startswith(BAD_PREFIX)
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not bad
    assert _evaluate(t,t.solution)[0]>=2/3
