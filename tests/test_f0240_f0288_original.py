"""Amostras históricas com critério explícito, não prova semântica geral."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0240_f0288_original.json').read_text())
BAD_PREFIX=('wrong-','swapped-','balance-omitted','acceleration-omitted','extra-',
            'impossible-', 'reference-root-', 'reference-heap-', 'C01-incorrect',
            'C02-swapped', 'C04-reversed', 'C05-unrelated', 'C06-definition',
            'C07-wrong', 'C08-wrong', 'C23-wrong', 'C24-contribute',
            'full-seven-')
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original_samples(case):
    t=get_task(case['key'])
    bad=case['label'].startswith(BAD_PREFIX)
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not bad
    assert _evaluate(t,t.solution)[0]>=2/3
