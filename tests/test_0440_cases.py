"""test_0440_cases — wyodrębnione z tests/test_audit_replay_0156_0275.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from fixture_paths import FIXTURES
import json

CASES=json.loads((FIXTURES/'f0156_f0275_original.json').read_text())


BAD=('rls_policy_', 'literal_gold_', 'resumed_literal_gold', 'wrong_product_', 'C17-fault')

# Odpowiedzi zamrożone PRZED doprecyzowaniem kontraktu, które autor odrębnie
# uznał za nieaktualne: `JSONdata/audit_data/pilot-rdzenia-25-decyzje-kontraktu-ts-9254fa80a4f5.json`
# (`decision: superseded_reference`, `frozen_answer_score_under_current_contract: 0.0`).
# Dla `instr-h-zakaz-cyfr` polecenie wymaga opisu pułapki rachunkowej, a ta
# zamrożona odpowiedź tylko ostrzega przed cyframi w numeracji — więc 0,00 jest
# wyrokiem zgodnym z decyzją, nie regresją gradera. Pominiecie (nie xfail):
# to nie usterka, tylko artefakt starszej wersji pytania.
SUPERSEDOWANE={('instr-h-zakaz-cyfr', 'correct_product_digit_free_howto')}


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_cases(case):
    t=get_task(case['key'])
    if (case['key'], case['label']) in SUPERSEDOWANE:
        pytest.skip('wzorcowo zastapiona przez kontrakt ts-9254fa80a4f5 (decyzje-kontraktu JSON)')
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not case['label'].startswith(BAD)
    # Referencja przez właściciela reguły ogrodzeń (A25), nie gołe `t.solution`.
    from localbench.v3.reference import reference_solution
    assert _evaluate(t,reference_solution(t))[0]>=2/3

