"""test_2040_odrzucenie_przechodzi — wyodrębnione z tests/test_shard10_f0491_weak_etag_reject.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-etag-slaby")


def test_odrzucenie_przechodzi():
    odp = ("Słaby walidator (W/, weak) nie przechodzi porównania silnego If-Match — zgodny serwer "
           "odrzuci warunek (412 Precondition Failed). Do zapisu silny (strong) ETag identyczny "
           "bajt w bajt; przy Vary: Accept-Encoding osobny ETag dla gzip i kompresji.")
    assert _evaluate(TASK, odp)[0] == 1.0

