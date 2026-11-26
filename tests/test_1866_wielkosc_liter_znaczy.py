"""test_1866_wielkosc_liter_znaczy — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import base64
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_wielkosc_liter_znaczy():
    odp = "Base64: QWXH — to kodowanie (każdy może odkodować), nie szyfrowanie."
    assert base64.b64decode("QWXH") != b"Ala"
    assert _evaluate(TASK, odp)[0] < 2 / 3

