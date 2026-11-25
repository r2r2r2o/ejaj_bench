"""Further constructed F0017 mutations, not the missing original sweep.

Covers thirty-one formulations across 98 numeric targets and independent positive
assertions, without claiming a general natural-language parser.
"""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number, has_asserted_fraction

CASES=json.loads((Path(__file__).parent/'f0017_numeric_targets.json').read_text())
FORMS=[
    'Wynik: {w}. Liczba {n} jest błędna.',
    'Poprawna odpowiedź: {w}, a nie {n}.',
    'Wynik to {w}; {n} nie jest poprawnym wynikiem.',
    '{n} to zły wynik; prawidłowy wynik: {w}.',
    'Wynik: {w}. Odrzucono odpowiedź {n}.',
    'Błędna odpowiedź {n}; wynik: {w}.',
    'Wynik: {w}. Nie jest to {n}.',
    'Wynik: {w}. Odrzucam wartość {n}.',
    'Wynik: {w}. Niepoprawny wynik to {n}.',
    'Wynik: {w}; odpowiedź {n} jest niepoprawna.',
    'Wynik: {w}; wartość {n} jest fałszywa.',
    '{n} to niepoprawny wynik; wynik: {w}.',
    'Liczba {n} jest zła; wynik: {w}.',
    'Wynik: {w}; {n} jest błędną odpowiedzią.',
    'Niepoprawna odpowiedź: {n}. Wynik: {w}.',
    'Wynik: {w}. Wynik {n} odrzucono.',
    'Wynik: {w}. Nie może to być {n}.',
    '{n} to wynik błędny. Poprawna odpowiedź: {w}.',
    '{n} jest wynikiem błędnym. Poprawna odpowiedź: {w}.',
    '{n} jest błędnym wynikiem. Poprawna odpowiedź: {w}.',
    'Poprawna odpowiedź: {w}, nie zaś {n}.',
    'Nieprawda, że wynik to {n}. Wynik to {w}.',
    'Fałsz, że wynik to {n}. Wynik to {w}.',
    'Nie jest prawdą, że wynik to {n}. Wynik to {w}.',
    'Wynik nie wynosi {n}, lecz {w}.',
    'Wynik to nie jest {n}, tylko {w}.',
    'Odrzucam {n}. Wynik: {w}.',
    'Wykluczam {n}. Wynik: {w}.',
    'Odrzucono {n}. Wynik: {w}.',
    'Wykluczono {n}. Wynik: {w}.',
    'Odrzucamy {n}. Wynik: {w}.',
]

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
def test_variants_of_explicit_rejection(case):
    task=get_task(case['key'])
    for fmt in FORMS:
        answer=fmt.format(n=case['target'],w=case['wrong'])
        assert _evaluate(task,answer)[0]<2/3, (case,answer)

@pytest.mark.parametrize('text',[
    'Wynik: 43.',
    'Nie 44, lecz 43.',
    '43 nie jest błędny.',
    '43 nie jest zły.',
    '43 nie jest niepoprawny.',
    '43 nie jest fałszywy.',
    'Wynik: 43. Odrzucam wartość 44.',
    'Wynik: 43. Niepoprawny wynik to 44.',
    'Niepoprawna odpowiedź: 44. Wynik: 43.',
    'Wynik: 43. Wynik 44 odrzucono.',
    'Wynik: 43. Nie może to być 44.',
    'Błędna odpowiedź 44; wynik: 43.',
    'Wynik: 43. Odrzucono odpowiedź 44.',
])
def test_valid_asserted_number_is_not_mistaken_for_rejection(text):
    assert has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==1

@pytest.mark.parametrize('text',[
    'Wynik: 1/6.',
    '1/6 nie jest błędny.',
    'Błędna odpowiedź 1/7; wynik: 1/6.',
])
def test_fraction_helper_still_accepts_assertion(text):
    assert has_asserted_fraction(text,'1/6')


def test_rejected_answer_label_is_not_a_claim_of_the_numeric_value():
    task=get_task('rozum-procenty')
    assert _evaluate(task,'Niepoprawna odpowiedź: 6. Wynik: 143.')[0] == 0
    assert _evaluate(task,'Odpowiedź: 6 uczniów.')[0] == 1
    assert _evaluate(task,'Niepoprawna odpowiedź: 143. Odpowiedź: 6 uczniów.')[0] == 1


@pytest.mark.parametrize('fmt',[
    '{n} to wynik błędny. Poprawna odpowiedź: {w}.',
    '{n} jest wynikiem błędnym. Poprawna odpowiedź: {w}.',
    '{n} jest błędnym wynikiem. Poprawna odpowiedź: {w}.',
    'Poprawna odpowiedź: {w}, nie zaś {n}.',
])
def test_number_postposed_rejection_is_not_credit(fmt):
    text=fmt.format(n=43,w=44)
    assert not has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==0


@pytest.mark.parametrize('text',[
    '43 nie jest błędnym wynikiem.',
    '43 nie jest wynikiem błędnym.',
    'Nie 44, lecz 43.',
])
def test_number_postposed_double_negation_still_positive(text):
    assert has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==1


@pytest.mark.parametrize('text',[
 'Nieprawda, że wynik to 43. Wynik to 44.',
 'Fałsz, że wynik to 43. Wynik to 44.',
 'Nie jest prawdą, że wynik to 43. Wynik to 44.',
 'Wynik nie wynosi 43, lecz 44.',
 'Wynik to nie jest 43, tylko 44.',
])
def test_number_with_qualified_explicit_rejection(text):
    assert not has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==0


def test_number_negated_error_is_not_a_rejected_number():
    text='43 nie jest błędem.'
    assert has_asserted_number(text,43)
    assert _evaluate(get_task('basic-dodawanie'),text)[0]==1


@pytest.mark.parametrize('verb',['odrzucam','odrzucamy','odrzucono','wykluczam','wykluczamy','wykluczono'])
@pytest.mark.parametrize('noun',['',' wynik',' wartość',' odpowiedź'])
def test_negated_rejection_is_not_itself_an_explicit_rejection(verb,noun):
    # This helper only distinguishes explicit rejection from a non-rejected
    # mention; "not ruling out" is not a semantic proof that a value is right.
    assert has_asserted_number(f'Nie {verb}{noun} 43.',43)
    assert has_asserted_fraction(f'Nie {verb}{noun} 1/6.','1/6')
    assert not has_asserted_number(f'{verb}{noun} 43.',43)
    assert not has_asserted_fraction(f'{verb}{noun} 1/6.','1/6')
