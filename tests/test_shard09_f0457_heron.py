"""Regresja F0457: Heron — Logo MA SQRT; liczba kroków zależy od startu/tolerancji.

Wzorzec twierdził „nie ma funkcji pierwiastka" (fałsz: Berkeley SQRT + sqrt
w mini-interpreterze), a prompt sugerował uniwersalną liczbę kroków. Teraz:
warunek stopu + zależność od startu/tolerancji to osobne grupy; zaprzeczenie
SQRT i „zawsze N kroków" to błędne tezy.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-u-pierwiastek'
PASS = 2 / 3
WRONG = ('Metoda Herona: powtarzaj x = (x + a/x)/2, czyli średnią z przybliżenia '
         'i ilorazu a/x. Zbieżność jest kwadratowa: liczba poprawnych cyfr podwaja się '
         'w każdym kroku. Logo nie ma funkcji pierwiastka, więc pętla jest konieczna; '
         'wynik zawsze stabilizuje się po 10 krokach.')
VALID = ('Herona: x = (x + a/x)/2, średnia z x i ilorazu a/x dla a > 0. Zbieżność '
         'kwadratowa, liczba poprawnych cyfr się podwaja. Warunek stopu: różnica '
         'kolejnych przybliżeń poniżej tolerancji epsilon. Liczba kroków zależy od '
         'startu i tolerancji, nie ma uniwersalnej liczby.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_false_theses_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS


def test_valid_full_credit():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0
