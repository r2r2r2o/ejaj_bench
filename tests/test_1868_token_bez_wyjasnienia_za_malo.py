"""test_1868_token_bez_wyjasnienia_za_malo — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_token_bez_wyjasnienia_za_malo():
    assert _evaluate(TASK, "Base64: QWxh")[0] < 2 / 3

