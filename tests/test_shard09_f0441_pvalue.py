"""Regresja F0441: p-wartość — gołe „szans"/„efekt" premiowały błędną tezę.

„3% szans, że hipoteza prawdziwa" i „efekt duży" dostawały 1.0. Teraz: warunkowy
ogon (dane przy H0), jawne odrzucenie odczytania posterior i ogon „takie lub
bardziej skrajne".
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'stat-p-wartosc'
B = 'stat-h-pvalue-to-nie-szanse'
PASS = 2 / 3
WRONG_A = ('p = 0,03 oznacza, że hipoteza zerowa H0 jest prawdziwa z prawdopodobieństwem 97% '
           '— tylko 3% szans, że wynik to przypadek. Efekt jest więc duży i ważny, wielkość '
           'efektu potwierdza wynik istotny przy alfa 0,05 z próby.')
WRONG_B = ('p = 0,03 to 3% szans, że różnica wynika z przypadku — hipoteza zerowa o braku '
           'różnic jest więc prawie na pewno fałszywa. Gdyby zebrać większą próbę, szanse by '
           'spadły, a wielkość efektu mówi sama za siebie.')


def test_references_full_credit():
    for key in (A, B):
        t = get_task(key)
        assert _evaluate(t, t.solution or '')[0] == 1.0, key


def test_prompts_partial():
    for key in (A, B):
        t = get_task(key)
        assert _evaluate(t, t.prompt or '')[0] < PASS, key


def test_posterior_reading_no_credit_a():
    assert _evaluate(get_task(A), WRONG_A)[0] < PASS


def test_posterior_reading_no_credit_b():
    assert _evaluate(get_task(B), WRONG_B)[0] < PASS
