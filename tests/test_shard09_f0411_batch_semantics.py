"""Regresja F0411: batch bez żargonu N+1 dostaje pełny kredyt.

Sto lookupów to sto zapytań, niekoniecznie 1+N — poprawny batch (Contains /
WHERE IN + dopasowanie z zachowaniem kolejności/powtórzeń/brakujących kluczy)
tracił grupę żargonu (0.75). Po fixie grupa kosztu przyjmuje też round trips
i semantykę wyniku.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-u-async-w-petli'
BATCHED = ("Zbierz klucze z listy i pobierz encje jednym zapytaniem (Contains, WHERE IN), potem dopasuj w pamięci "
           "zachowując kolejność, powtórzenia i brakujące klucze. Liczba zapytań spada do jednego.")

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_batched_no_jargon_full_credit():
    assert _evaluate(get_task(KEY), BATCHED)[0] == 1.0
