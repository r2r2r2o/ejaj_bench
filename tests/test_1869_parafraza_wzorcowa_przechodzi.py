"""test_1869_parafraza_wzorcowa_przechodzi — wyodrębnione z tests/test_shard10_f0459_b64_token.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-baza64")


def test_parafraza_wzorcowa_przechodzi():
    odp = "Base64: QWxh. To jawne kodowanie — każdy je odkoduje, brak poufności."
    assert _evaluate(TASK, odp)[0] == 1.0

