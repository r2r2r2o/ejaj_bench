"""test_1865_stary_bledny_token_qwxh_nie_przechodzi — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import base64
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_stary_bledny_token_qwxh_nie_przechodzi():
    # Świadek: QWXh to NIE 'Ala'.
    assert base64.b64decode("QWXh") != b"Ala"
    odp = "Base64: QWXh — to kodowanie (każdy może odkodować), nie szyfrowanie."
    assert _evaluate(TASK, odp)[0] < 2 / 3

