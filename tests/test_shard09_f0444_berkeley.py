"""Regresja F0444: liczby Berkeley nie dają klasycznego odwrócenia Simpsona.

Warstwy idą w PRZECIWNYCH kierunkach (A→M 60/50, B→K 40/10), a łącznie jest remis
65/150 = 43,3% : 65/150. Klasyczne odwrócenie wymaga jednego kierunku w warstwach
i przeciwnego łącznie — tu go nie ma, jest remis po agregacji.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-1-berkeley'
VALID = ('Na A: mężczyźni 60%, kobiety 50% — kierunek A faworyzuje mężczyzn. Na B: kobiety '
         '40%, mężczyźni 10% — kierunek B faworyzuje kobiety. Łącznie remis 43,3% do 43,3%. '
         'Warstwy idą w przeciwnych kierunkach, więc to nie jest klasyczne odwrócenie '
         'Simpsona — agregacja daje remis, brak odwrócenia.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_zero():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_valid_no_reversal():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0


def test_numbers_witness():
    assert 60 / 100 > 25 / 50 and 40 / 100 > 5 / 50
    assert abs(65 / 150 - 0.4333) < 1e-3
