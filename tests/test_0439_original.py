"""test_0439_original — wyodrębnione z tests/test_audit_replay_0145_0198.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from fixture_paths import FIXTURES
import json

CASES=json.loads((FIXTURES/'f0145_f0198_original.json').read_text())


BAD_PREFIX=('omits_', 'wrong_', 'stage_', 'swapped_', 'literal_gold_', 'final_literal_gold_', 'resumed_literal_gold', 'effective_gold', 'numbered_digit_')

# F0193 (`instr-u-format-liczbowy`) nie jest tu już wyjątkiem: grader rozróżnia
# dziś OGŁOSZENIE wyniku („wynik … to 3,33”, `wynik: 3,33`, liczba w osobnej linii)
# od WZMIANKI („wyniku 3,3”), więc zamrożona odpowiedź przechodzi pełnym punktem.
# Szczegóły i kontrprzykłady: `tests/test_instr_u_format_ogloszenie_wyniku.py`.


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original(case):
    t=get_task(case['key'])
    score = _evaluate(t, case['answer'])[0]
    partial_scores = {
        ('F0145', 'stage_then_abort_never_complete'): .75,
        ('F0167', 'literal_gold_binary_delta_claim'): 2/3,
    }
    if (case['finding'], case['label']) in partial_scores:
        assert score == partial_scores[case['finding'], case['label']]
    else:
        bad = case['label'].startswith(BAD_PREFIX)
        assert (score >= 2/3) is not bad
    # Referencja przez właściciela reguły ogrodzeń (A25), nie gołe `t.solution`.
    from localbench.v3.reference import reference_solution
    assert _evaluate(t,reference_solution(t))[0]>=2/3

