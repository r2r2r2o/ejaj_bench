"""test_1862_pusta_odpowiedz_zero — wyodrębnione z tests/test_shard10_f0458_rot13_cipher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rot13")


def test_pusta_odpowiedz_zero():
    assert _evaluate(TASK, "")[0] == 0.0

