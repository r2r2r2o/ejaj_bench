"""Regresja F0449: kreski mają być POZIOME na wspólnej linii, co 50.

Stary wzorzec rysował kreski N/E/S/W (start na północ + rt 90 w pętli), a grader
sprawdzał tylko liczbę/długości/przerwy. Teraz: poziome + wspólna linia + odstęp
start-to-start 50.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-kreski'
OLD_REF = 'repeat 4 [ pu fd 50 pd fd 10 pu fd 40 rt 90 ]'


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_old_nesw_reference_zero():
    assert _evaluate(get_task(KEY), OLD_REF)[0] == 0.0


def test_vertical_zero():
    assert _evaluate(get_task(KEY), 'repeat 4 [ pd fd 10 pu fd 40 ]')[0] == 0.0


def test_wrong_spacing_zero():
    assert _evaluate(get_task(KEY), 'rt 90 repeat 4 [ pd fd 10 pu fd 20 ]')[0] == 0.0
