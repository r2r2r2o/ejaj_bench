"""test_2039_stara_konsekwencja_nie_przechodzi — wyodrębnione z tests/test_shard10_f0491_weak_etag_reject.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-etag-slaby")


def test_stara_konsekwencja_nie_przechodzi():
    odp = ("Słaby ETag (W/, weak) to równoważność semantyczna, nie bajt w bajt — "
           "a If-Match wymaga porównania silnego. Serwer wysyła silny (strong) ETag. "
           "Vary: Accept-Encoding psuje porównanie, bo kompresja gzip zmienia reprezentację. "
           "Bez poprawki grozi utracona aktualizacja (lost update) — warunek przejdzie mimo zmiany treści.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

