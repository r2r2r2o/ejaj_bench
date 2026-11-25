"""Regresja F0445: roczne r = 0,9 NIE wyznacza korelacji letniej.

Dwa zbiory o tym samym pooled r = 0,9 dają w lecie +1 albo −1; lato też nie ustala
temperatury. Stare „spada do zera" traci grupę kluczową; upał zostaje wiarygodnym
zakłóceniem, ale prompt go nie dowodzi.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-2-pulapka-kowariancji'
PASS = 2 / 3
VALID = ('Zmienną zakłócającą jest temperatura (upał, wspólna przyczyna). Z rocznego r = 0,9 '
         'nie wynika letnie r: w zależności od danych lato może dać dowolny znak, +1 albo '
         '−1. Lato nie ustala temperatury, więc zmienność w lecie zostaje.')
OLD = ('Zmienną zakłócającą jest temperatura. Po ograniczeniu do lata korelacja spada '
       'niemal do zera, bo znika wspólna zmienność.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_valid_not_determined():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0


def test_old_falls_to_zero_claim_loses_key_group():
    assert _evaluate(get_task(KEY), OLD)[0] < 1.0
