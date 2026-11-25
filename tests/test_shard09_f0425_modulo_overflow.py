"""Regresja F0425: warunkowe dodawanie rozmiaru zamiast podwójnego modulo.

Bezwarunkowe ((h % s) + s) % s przepełnia int dla s=INT_MAX (sama arytmetyka,
bez wykonywania UB): r+s ląduje poza int przed drugim modulo. Wzorzec zaleca
dodawanie tylko dla ujemnego r przy dodatnim rozmiarze.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-v-modulo-dla-ujemnych'
SAFE = ('Dzielenie obcina ku zeru (truncation), reszta ma znak dzielnej: -7 % 4 to -3, '
        'zakres od -3 do 3, ujemny indeks czyta poza tablicą. Poprawka: r = hash % rozmiar; '
        'jeśli r < 0, dodaj rozmiar tylko gdy ujemny — warunkowo, bo bezwarunkowe dodawanie przepełnia.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_unconditional_double_mod_overflows():
    size, h = 2**31 - 1, 2**31 - 2
    r = h % size
    assert r + size > 2**31 - 1

def test_conditional_addition_stays_in_range():
    assert 0 <= -3 + 4 < 4

def test_safe_normalization_full_credit():
    assert _evaluate(get_task(KEY), SAFE)[0] == 1.0
