"""Regresja F0424: fwrite z jawną liczbą to pełnoprawna naprawa.

Pięć bajtów bez NUL to blok bajtów, nie napis — wypisanie go przez fwrite
z liczbą 5 było punktowane 0.6 za brak „sześciobajtowego" słownictwa. Po
fixie obie naprawy (terminowany napis / blok bajtów) dają pełne punkty.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-h-brak-zakonczenia-nul'
FWRITE = ('Pięć bajtów bez terminatora NUL to nie napis w C — printf z %s nie zna końca '
          'i czyta dalej poza bufor. Skoro to blok bajtów, wypisz go przez fwrite z jawną '
          'liczbą: fwrite(buf, 1, 5) wypisze dokładnie pięć znaków o znanej długości.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0

def test_bounded_byte_output_full_credit():
    assert _evaluate(get_task(KEY), FWRITE)[0] == 1.0
