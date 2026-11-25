"""Regresja F0422: nowe GCC ostrzegają o sizeof na parametrze-tablicy.

„Nie ostrzega przy -Wall" jest prawdą tylko o starszych kompilatorach —
GCC 14 daje -Wsizeof-array-argument. Wzorzec i prompt przypięte do epoki,
a pełne punkty wymagają nazwy diagnostyki albo zakresu (nowe GCC).
"""
import shutil
import subprocess
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-h-sizeof-tablicy-w-funkcji'
OLD = ('Tablica jako argument rozpada się na wskaźnik. sizeof daje rozmiar wskaźnika, 8 bajtów. '
       'W main rozmiar tablicy 40. Kompilator nie ostrzega przy -Wall, bo kod formalnie poprawny. '
       'Poprawka: makro ROZMIAR_TAB albo const size_t z sizeof(tab) / sizeof(tab[0]).')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_old_no_warning_claim_loses_scope_group():
    assert _evaluate(get_task(KEY), OLD)[0] == 0.83

def test_modern_gcc_warns_on_sizeof_array_parameter(tmp_path):
    if not shutil.which('gcc'):
        pytest.skip('brak gcc')
    src = tmp_path / 's.c'
    src.write_text('#include <stdio.h>\nvoid f(int tab[]) {\n'
                   '    printf("%zu\\n", sizeof(tab) / sizeof(tab[0]));\n}\n')
    proc = subprocess.run(['gcc', '-Wall', '-fsyntax-only', str(src)],
                          capture_output=True, text=True, timeout=60)
    assert 'Wsizeof-array' in proc.stderr
