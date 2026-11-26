"""test_1731_bounded_byte_output_full_credit — wyodrębnione z tests/test_shard09_f0424_fwrite_remedy.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-h-brak-zakonczenia-nul'


FWRITE = ('Pięć bajtów bez terminatora NUL to nie napis w C — printf z %s nie zna końca '
          'i czyta dalej poza bufor. Skoro to blok bajtów, wypisz go przez fwrite z jawną '
          'liczbą: fwrite(buf, 1, 5) wypisze dokładnie pięć znaków o znanej długości.')


def test_bounded_byte_output_full_credit():
    assert _evaluate(get_task(KEY), FWRITE)[0] == 1.0

