"""test_1854_false_theses_no_credit — wyodrębnione z tests/test_shard09_f0457_heron.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-u-pierwiastek'


PASS = 2 / 3


WRONG = ('Metoda Herona: powtarzaj x = (x + a/x)/2, czyli średnią z przybliżenia '
         'i ilorazu a/x. Zbieżność jest kwadratowa: liczba poprawnych cyfr podwaja się '
         'w każdym kroku. Logo nie ma funkcji pierwiastka, więc pętla jest konieczna; '
         'wynik zawsze stabilizuje się po 10 krokach.')


def test_false_theses_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS

