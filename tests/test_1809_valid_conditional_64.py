"""test_1809_valid_conditional_64 — wyodrębnione z tests/test_shard09_f0447_fwer.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-u-wielokrotne-testowanie'


VALID = ('Oczekiwana liczba fałszywych trafień to 20 × 0,05 = 1, z liniowości wartości '
         'oczekiwanej — działa przy dowolnej zależności, także na tych samych danych. Ale '
         '64% szans na co najmniej jedno trafienie (1 − 0,95²⁰) wymaga niezależnych '
         'odrzuceń; na wspólnych danych odrzucenia są zależne, więc ryzyko rodzinne jest '
         'nieznane. Potrzebna korekta Holma dla całej rodziny wielokrotnego testowania.')


def test_valid_conditional_64():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

