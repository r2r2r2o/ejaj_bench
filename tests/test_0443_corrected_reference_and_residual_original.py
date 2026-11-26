"""test_0443_corrected_reference_and_residual_original — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0173_f0179_f0197_original.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_corrected_reference_and_residual_original(case):
    t=get_task(case['key'])
    assert _evaluate(t,t.solution)[0]==1
    # F0179 pozostaje niejednoznaczną uwagą poboczną; nie wymuszamy jej odrzucenia.
    original_bad=case['finding']=='F0173' or case['label']=='resumed_literal_gold'
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not original_bad
    if case['finding']=='F0173':
        assert 'nie chronią przed nowymi wierszami' in t.solution
    elif case['finding']=='F0179':
        assert 'dwóch różnych relacji' in t.solution
    else:
        assert 'binarnie zgodne' in t.solution

