"""Regresja F0452/F0453: logo-podstawy — cztery niezależne znaczenia + kara za błędne pd.

Stare 3 fragmenty cross-command nie sprawdzały pd (F0452) i odrzucały naturalne
parafrazy (F0453, 0.0). Nowy _basics: segment per etykieta, znaczenie w segmencie,
błędna teza tnie ×0,5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-podstawy'
PASS = 2 / 3


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.expect or '')[0] == 1.0


def test_prompt_zero():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_wrong_pd_no_credit():
    wrong = ('fd 50 — żółw idzie 50 kroków do przodu. rt 90 — obrót w prawo o 90 stopni. '
             'pu — pióro do góry, nie rysuje. pd — pióro do dołu, ale nadal nie rysuje, '
             'tylko przesuwa żółwia.')
    assert _evaluate(get_task(KEY), wrong)[0] < PASS


def test_wrong_pu_draws_no_credit():
    wrong = 'fd idzie do przodu. rt skręca w prawo. pu rysuje linię. pd opuszcza pióro i rysuje.'
    assert _evaluate(get_task(KEY), wrong)[0] < PASS


def test_valid_four_definitions():
    valid = ('fd: ruch do przodu o daną liczbę kroków. rt: skręt w prawo o dany kąt. '
             'pu: podniesienie pióra, tryb bez rysowania. pd: opuszczenie pióra, tryb '
             'z rysowaniem.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0
