"""Regresja F0433: jawnie zamienione etykiety par wartości dają 0.

Strażnik labeled_pair_guard odrzuca tylko jawne przypisanie etykiety
do cudzej wartości pary. Nieetykietowane pary w dowolnej kolejności
i poprawne etykiety delegują do bazowego evaluatora bez zmian.
"""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

@pytest.mark.parametrize('key,answer', [
    ('prob-wartosc-oczekiwana', 'E = 2,9167, Var = 3,5'),
    ('prob-wartosc-oczekiwana', 'E(X) = 35/12, Var(X) = 3,5'),
    ('prob-wartosc-oczekiwana', 'Wartość oczekiwana wynosi 2,92, wariancja 3,5'),
    ('prob-niezalezne-zdarzenia', 'P(A∩B) = 0,7, P(A∪B) = 0,2'),
    ('stat-hard-5-mediana-parzysta', 'mediana 12, rozstęp 9'),
])
def test_explicit_swap_scores_zero(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 0.0


@pytest.mark.parametrize('key,answer', [
    ('prob-wartosc-oczekiwana', 'E = 3,5, Var = 2,9167'),
    ('prob-wartosc-oczekiwana', 'E(X) = 3,5, Var(X) = 35/12'),
    ('prob-niezalezne-zdarzenia', 'P(A∩B) = 0,2, P(A∪B) = 0,7'),
    ('stat-hard-5-mediana-parzysta', 'mediana 9, rozstęp 12'),
    ('prob-wartosc-oczekiwana', '3,5 oraz 2,9167'),
    ('prob-wartosc-oczekiwana', '2,9167 oraz 3,5'),
    ('stat-hard-5-mediana-parzysta', '9 oraz 12'),
    ('stat-hard-5-mediana-parzysta', '12 oraz 9'),
])
def test_correct_or_unlabeled_delegated(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 1.0


@pytest.mark.parametrize('key,answer', [
    ('stat-hard-5-mediana-parzysta', 'mediana 9'),
    ('stat-hard-5-mediana-parzysta', 'lorem ipsum 9'),
])
def test_partial_still_zero(key, answer):
    assert _evaluate(get_task(key), answer)[0] == 0.0
