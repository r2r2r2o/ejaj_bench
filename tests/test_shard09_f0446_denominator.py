"""Regresja F0446: średnia na klienta vs na transakcję — wzorzec miał role odwrócone.

Klientów jest MNIEJ niż transakcji, więc średnia NA KLIENTA jest WIĘKSZA (120 zł),
a na transakcję mniejsza (45 zł). Mniejszy mianownik → większa średnia.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-3-pulapka-sredniej'
PASS = 2 / 3
VALID = ('Obie średnie dzielą tę samą sumę paragonów przez inny mianownik: klientów jest '
         'mniej niż transakcji, więc 120 zł to średnia na klienta, a 45 zł na transakcję. '
         'Mniejszy mianownik daje większą średnią.')


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0


def test_prompt_partial():
    t = get_task(KEY)
    assert _evaluate(t, t.prompt or '')[0] < PASS


def test_valid_denominator_direction():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0


def test_reference_says_120_per_client():
    assert '120' in (get_task(KEY).solution or '')
