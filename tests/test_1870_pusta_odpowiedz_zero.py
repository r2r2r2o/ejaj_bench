"""test_1870_pusta_odpowiedz_zero — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_pusta_odpowiedz_zero():
    assert _evaluate(TASK, "")[0] == 0.0

