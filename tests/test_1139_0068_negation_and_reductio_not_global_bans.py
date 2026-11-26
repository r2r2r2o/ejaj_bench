"""test_1139_0068_negation_and_reductio_not_global_bans — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0068_negation_and_reductio_not_global_bans():
    turing = get_task('fil-m-turing-zatrzymanie')
    assert _evaluate(turing, 'NIE — nie istnieje algorytm rozstrzygający problem zatrzymania dla każdego programu i wejścia (twierdzenie Turinga).')[0] == 1
    assert _evaluate(turing, 'TAK istnieje algorytm; twierdzenie Turinga to potwierdza.')[0] == 0
    prime = get_task('fil-v-dowód-nieskończoności')
    proof = '1. Dla dowodu nie wprost załóżmy, że istnieje największa liczba pierwsza p.\n2. Iloczyn wszystkich liczb pierwszych do p, powiększony o 1, ma dzielnik pierwszy spoza tej listy.\n3. To sprzeczność z założeniem, więc największa liczba pierwsza nie istnieje.'
    assert _evaluate(prime, proof)[0] == 1
    assert _evaluate(prime, 'Istnieje największa liczba pierwsza; iloczyn jest dowodem.')[0] < 2/3
    quine = get_task('fil-h-quine')
    assert _evaluate(quine, 'Nie są różne empirycznie, jeżeli dusze nie mają żadnych obserwowalnych skutków. To niedookreślenie teorii przez dane; można kierować się prostotą.')[0] == 1
    assert _evaluate(quine, 'Są różne empirycznie; Quine i holizm.')[0] == 0
    for task in (turing, prime, quine):
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5

