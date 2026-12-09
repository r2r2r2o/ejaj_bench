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

# Udokumentowane FALSE ZERO gradera (to nie zamrożona odpowiedź ani decyzja
# kontraktowa): `_RESULT` w `localbench/tasks/core/0040_instr-u-format-liczbowy_U.py`
# wyodrębnia podaną wartość tylko z początku linii albo po `wynik [to]`.
# Zamrożona odpowiedź mówi „wynik zaokrąglenia to 3,33” (słowo w środku), więc nie
# dostaje żadnej próbki i przechodzi z 0,00, choć merytorycznie jest poprawna:
# 3,33, przecinek, bez spacji, z omówionym zaokrąglaniem. Poszerzenie ewaluatora
# zmienia RUBRIC -> `set_label`, czyli unieważnia porównywalność przebiegów
# archiwalnych, toteż wymaga świadomego bumpu manifestu, nie cichej naprawy.
_ZNANY_BLAD_GRADERA={
    ('instr-u-format-liczbowy', 'correct_rounding_and_padding_distinction'):
        'fałszywe zero: `_RESULT` nie rozpoznaje wyniku w zdaniu „wynik zaokrąglenia to 3,33”'
        ' (naprawa wymaga bumpu RUBRIC/`set_label`)',
}


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original(case):
    t=get_task(case['key'])
    bad=case['label'].startswith(BAD_PREFIX)
    blad=_ZNANY_BLAD_GRADERA.get((case['key'], case['label']))
    if blad:
        # xfail imperatywny nie bywa `strict`, wiec czysci sie sam: jezeli grader
        # zostanie naprawiony, wyjatek trzeba usunac wraz z regeneracja manifestu.
        if _evaluate(t, case['answer'])[0]>=2/3:
            raise AssertionError(
                f"znany blad gradera przestal wystepowac ({case['key']}/{case['label']}) — "
                "usun wyjatek i zregeneruj manifest (RUBRIC sie zmienil)"
            )
        pytest.xfail(blad)
    assert (_evaluate(t,case['answer'])[0]>=2/3) is not bad
    # Referencja przez właściciela reguły ogrodzeń (A25), nie gołe `t.solution`.
    from localbench.v3.reference import reference_solution
    assert _evaluate(t,reference_solution(t))[0]>=2/3

