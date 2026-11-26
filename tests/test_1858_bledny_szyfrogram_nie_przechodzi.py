"""test_1858_bledny_szyfrogram_nie_przechodzi — wyodrębnione z tests/test_shard10_f0458_rot13_cipher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_bledny_szyfrogram_nie_przechodzi():
    odp = ("ROT13: Uryyc — to tylko podstawienie bez klucza (trywialnie odwracalne), "
           "więc nie daje żadnej poufności.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

