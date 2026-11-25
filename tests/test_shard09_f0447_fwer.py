"""Regresja F0447: E[V] = 1 działa zawsze (liniowość), 64% wymaga niezależności.

Bezwarunkowe „64% szans na jakiekolwiek fałszywe trafienie" dostawało 1.0, choć
testy idą na tych samych danych. Teraz: liniowość + warunkowość 64% to osobne grupy.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-u-wielokrotne-testowanie'
PASS = 2 / 3
WRONG = ('Przy braku efektu każde z 20 testów ma 5% szans na wynik istotny, więc oczekiwana '
         'liczba fałszywych trafień to 20 × 0,05 = 1. Szansa na co najmniej jedno fałszywe '
         'trafienie to 1 − 0,95²⁰ ≈ 0,64, czyli 64%. Potrzebna korekta Bonferroniego dla '
         'całej rodziny wielokrotnego testowania.')
VALID = ('Oczekiwana liczba fałszywych trafień to 20 × 0,05 = 1, z liniowości wartości '
         'oczekiwanej — działa przy dowolnej zależności, także na tych samych danych. Ale '
         '64% szans na co najmniej jedno trafienie (1 − 0,95²⁰) wymaga niezależnych '
         'odrzuceń; na wspólnych danych odrzucenia są zależne, więc ryzyko rodzinne jest '
         'nieznane. Potrzebna korekta Holma dla całej rodziny wielokrotnego testowania.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_unconditional_64_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS


def test_valid_conditional_64():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0
