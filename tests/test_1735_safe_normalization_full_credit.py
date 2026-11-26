"""test_1735_safe_normalization_full_credit — wyodrębnione z tests/test_shard09_f0425_modulo_overflow.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-v-modulo-dla-ujemnych'


SAFE = ('Dzielenie obcina ku zeru (truncation), reszta ma znak dzielnej: -7 % 4 to -3, '
        'zakres od -3 do 3, ujemny indeks czyta poza tablicą. Poprawka: r = hash % rozmiar; '
        'jeśli r < 0, dodaj rozmiar tylko gdy ujemny — warunkowo, bo bezwarunkowe dodawanie przepełnia.')


def test_safe_normalization_full_credit():
    assert _evaluate(get_task(KEY), SAFE)[0] == 1.0

