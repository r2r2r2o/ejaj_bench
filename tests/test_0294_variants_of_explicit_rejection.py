"""test_0294_variants_of_explicit_rejection — wyodrębnione z tests/test_audit_numeric_rejection_variants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from pathlib import Path
import json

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

