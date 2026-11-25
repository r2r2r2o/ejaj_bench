"""Regresja F0443: test A/B — liczy się przedział dla RÓŻNICY, nie nakładanie.

SE(B−A) = √(0,1·0,9/1000 + 0,105·0,895/1000) ≈ 1,36 p.p.; 95% CI dla różnicy
obejmuje zero. Nakładanie przedziałów brzegowych to za słaby argument.
"""
import math

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-test-ab'
VALID = ('Różnica B−A to 0,5 p.p. z SE ≈ 1,36 p.p. przy niezależnych grupach, więc 95% '
         'przedział dla różnicy obejmuje zero — brak istotnej przewagi. Liczy się '
         'bezpośredni test dwóch proporcji, nie nakładanie przedziałów brzegowych.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_zero():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] == 0.0


def test_valid_difference_interval():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0


def test_se_witness():
    se = math.sqrt(0.1 * 0.9 / 1000 + 0.105 * 0.895 / 1000)
    assert abs(se * 100 - 1.356) < 0.01
    assert (0.005 - 1.96 * se) < 0 < (0.005 + 1.96 * se)
