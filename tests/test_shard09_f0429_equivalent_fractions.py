"""Regresja F0429: równoważne ułamki spoza literalnej whitelisty (shard 09).

frac_or_dec i prob_set akceptują dowolny niezanegowany ułamek a/b
o wartości w tolerancji od oczekiwanej. Złe mianowniki (F0430),
negacje i dzielenie przez zero nadal odrzucane.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

EQUIV = [
    ('stat-rozklad-dwumianowy', '2/8'),
    ('prob-kostka-suma', '2/12'),
    ('prob-sum-2-kostki', '10/72'),
    ('prob-karty-as', '198/1326'),
    ('prob-bayes-choroba', '99/594'),
    ('prob-bez-zwracania', '20/56'),
]

@pytest.mark.parametrize('key,equiv', EQUIV)
def test_equivalent_fraction_accepted(key, equiv):
    assert _evaluate(get_task(key), f'Odpowiedź: {equiv}')[0] == 1.0


@pytest.mark.parametrize('key,wrong', [
    ('stat-rozklad-dwumianowy', '1/40'),   # F0430: zły mianownik
    ('prob-iloczyn-trojki', '1/80'),       # F0430: zły mianownik
    ('stat-rozklad-dwumianowy', '3/8'),    # zła wartość
    ('stat-rozklad-dwumianowy', '2/0'),    # dzielenie przez zero
])
def test_wrong_denominator_rejected(key, wrong):
    assert _evaluate(get_task(key), f'Odpowiedź: {wrong}')[0] == 0.0


@pytest.mark.parametrize('answer', [
    'Odpowiedź to nie 2/8',
    '2/8 to błędny wynik, poprawny to 1/3',
])
def test_rejected_equivalent_not_counted(answer):
    assert _evaluate(get_task('stat-rozklad-dwumianowy'), answer)[0] == 0.0
