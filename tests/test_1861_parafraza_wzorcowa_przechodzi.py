"""test_1861_parafraza_wzorcowa_przechodzi — wyodrębnione z tests/test_shard10_f0458_rot13_cipher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_parafraza_wzorcowa_przechodzi():
    odp = "ROT13: Uryyb. To nie szyfrowanie, bo nie ma klucza — każdy odwróci podstawienie."
    assert _evaluate(TASK, odp)[0] == 1.0

