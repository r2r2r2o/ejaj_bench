"""Regresja F0427: warunkowanie 1/2 i 1/5 zamiast premiowanych dystraktorów.

Grupy premiowały 3/4 (i zaprzeczenie 1/2) oraz 5/36 i 1/6 zamiast 1/5;
wzorce były wewnętrznie sprzeczne. Po fixie poprawne posteriory dają 1.0,
a jawne zaprzeczenie poprawnej konkluzji tnie do 0,5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'prawd-u-warunkowanie-na-niezajsciu'
B = 'prawd-u-warunkowanie-na-sumie'
POPR_A = ('Druga nie była czarna, czyli była biała — warunkowanie odwrotne. Zostały 2 białe z 4 kul, '
          'więc P = 1/2, a nie 3/5. Wiedza o drugim losowaniu zmienia rozkład pierwszego (Bayes), '
          'a losowanie bez zwracania wiąże kolejność wyników.')
DYSTR_A = ('Warunkowanie odwrotne: informacja o drugim zmienia pierwsze, a nie 3/5. Bez zwracania kolejność '
           'ma znaczenie, Bayes aktualizuje. Poprawna odpowiedź to 3/4, nie 1/2.')
POPR_B = ('Sum dających 8 jest pięć par: (2,6),(3,5),(4,4),(5,3),(6,2). Tylko (3,5) ma trójkę, '
          'więc pod warunkiem sumy P = 1/5 = 0,2 — więcej niż 1/6. Warunkowanie na sumie wiąże rzuty; '
          'względem wszystkich 36 par część to 1/36 z 5/36.')
DYSTR_B = ('Warunkowanie na sumie: pięć par daje 8, więc odpowiedź to 5/36 względem wszystkich 36 par. '
           'Para (3,5) jest jedna z pięciu, ale liczymy 5/36, nie 1/5.')

def test_references_full_credit():
    assert _evaluate(get_task(A), get_task(A).solution or '')[0] == 1.0
    assert _evaluate(get_task(B), get_task(B).solution or '')[0] == 1.0

def test_correct_posteriors_full_credit():
    assert _evaluate(get_task(A), POPR_A)[0] == 1.0
    assert _evaluate(get_task(B), POPR_B)[0] == 1.0

def test_distractors_capped():
    assert _evaluate(get_task(A), DYSTR_A)[0] == 0.5
    assert _evaluate(get_task(B), DYSTR_B)[0] == 0.5
