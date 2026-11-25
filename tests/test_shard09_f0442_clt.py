"""Regresja F0442: CLT — słowa kluczowe premiowały „normalność dokładną i automatyczną".

Teza „rozkład średniej jest dokładnie normalny nawet dla małych prób" dostawała 0,75.
Teraz: obiekt CLT + zbieżność z warunkami + jawne „nie-dokładne dla małych n".
Świadek: Bernoulli(0,01)^20 ma ~82% masy w zerze — średnia z n=20 nie jest normalna.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-clt'
PASS = 2 / 3
WRONG = ('CLT mówi, że rozkład średniej z próby niezależnych obserwacji jest dokładnie '
         'normalny, automatycznie i zawsze — nawet dla małych prób. Dlatego testy '
         'i przedziały ufności działają przy n = 5 tak samo jak przy dużym n.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_zero():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_exact_normality_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS


def test_bernoulli_witness():
    # P(średnia z 20 prób Bernoulli(0,01) = 0) ≈ 0,82 — dalekie od normalności.
    assert abs(0.99**20 - 0.8179) < 1e-3
