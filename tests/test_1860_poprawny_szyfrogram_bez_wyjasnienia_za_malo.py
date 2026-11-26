"""test_1860_poprawny_szyfrogram_bez_wyjasnienia_za_malo — wyodrębnione z tests/test_shard10_f0458_rot13_cipher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_poprawny_szyfrogram_bez_wyjasnienia_za_malo():
    assert _evaluate(TASK, "ROT13: Uryyb")[0] < 2 / 3

