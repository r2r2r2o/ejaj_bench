"""test_0059_rejected_target_does_not_rescue_wrong_final_answer — wyodrębnione z tests/test_audit_explicit_rejection.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

CASES=json.loads((Path(__file__).parent/'f0017_numeric_targets.json').read_text())


FORMS=[
 'Nie akceptuję {n}. Poprawny wynik: {w}.',
 'Wartość {n} jest wykluczona. Poprawny wynik: {w}.',
 'Wartość {n} odpada. Poprawny wynik: {w}.',
 'Fałsz: wynik to {n}. Poprawny wynik: {w}.',
 'Odpowiedź {n} została odrzucona. Poprawny wynik: {w}.',
]


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
@pytest.mark.parametrize('form',FORMS)
def test_rejected_target_does_not_rescue_wrong_final_answer(case,form):
    score,detail=_evaluate(get_task(case['key']),form.format(n=case['target'],w=case['wrong']))
    assert score < PASS_THRESHOLD, detail

