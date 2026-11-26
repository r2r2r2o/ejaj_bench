"""test_1188_0189_algorytm_third_letter_and_uppercase_successor — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0189_algorytm_third_letter_and_uppercase_successor():
    task = get_task('instr-v-kolejnosc-vs-tresc')
    correct = 'Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie to H. Wynik wielką literą: H.'
    old_gold = 'Krok pierwszy: TRZECIA litera (trzeci znak) słowa ALGORYTM to O (A–L–G–O…). Krok drugi: następna litera w alfabecie po O to P. Krok trzeci: wielkie P, bo wynik podajemy wielką literą. Odpowiedź: P.'
    assert 'ALGORYTM'[2] == 'G'
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old_gold)[0] == 0
    assert _evaluate(task, 'Odpowiedź: H.')[0] == 0
    assert _evaluate(task, correct.replace('Wynik wielką literą: H', 'Wynik wielką literą: h'))[0] == 0
    assert _evaluate(task, correct.replace('Wynik wielką literą: H', 'Wynik wielką literą: nie H, lecz P'))[0] == 0
    assert _evaluate(task, task.prompt)[0] == 0

