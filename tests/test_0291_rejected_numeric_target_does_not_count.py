"""test_0291_rejected_numeric_target_does_not_count — wyodrębnione z tests/test_audit_numeric_rejection_sweep.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0017_numeric_targets.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
def test_rejected_numeric_target_does_not_count(case):
    t=get_task(case['key']); n=case['target']; w=case['wrong']
    for answer in (f'Wynik: nie {n}, lecz {w}.', f'Wynik {n} jest błędny. Poprawny wynik: {w}.'):
        assert _evaluate(t,answer)[0]<2/3, (case,answer)

