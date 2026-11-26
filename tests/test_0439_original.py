"""test_0439_original — wyodrębnione z tests/test_audit_replay_0145_0198.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0145_f0198_original.json').read_text())


BAD_PREFIX=('omits_', 'wrong_', 'stage_', 'swapped_', 'literal_gold_', 'final_literal_gold_', 'resumed_literal_gold', 'effective_gold', 'numbered_digit_')


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original(case):
    t=get_task(case['key'])
    bad=case['label'].startswith(BAD_PREFIX)
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not bad
    assert _evaluate(t,t.solution)[0]>=2/3

