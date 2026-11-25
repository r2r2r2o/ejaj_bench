"""Regresja F0491: rest-v-etag-slaby — zgodny serwer ODRZUCA (412).

Słaby walidator nie przechodzi porównania silnego, więc If-Match z W/
kończy się 412, a nie „przepuszczeniem mimo zmiany" i lost update.
Strażnik zbija starą konsekwencję do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-etag-slaby")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_konsekwencja_nie_przechodzi():
    odp = ("Słaby ETag (W/, weak) to równoważność semantyczna, nie bajt w bajt — "
           "a If-Match wymaga porównania silnego. Serwer wysyła silny (strong) ETag. "
           "Vary: Accept-Encoding psuje porównanie, bo kompresja gzip zmienia reprezentację. "
           "Bez poprawki grozi utracona aktualizacja (lost update) — warunek przejdzie mimo zmiany treści.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_odrzucenie_przechodzi():
    odp = ("Słaby walidator (W/, weak) nie przechodzi porównania silnego If-Match — zgodny serwer "
           "odrzuci warunek (412 Precondition Failed). Do zapisu silny (strong) ETag identyczny "
           "bajt w bajt; przy Vary: Accept-Encoding osobny ETag dla gzip i kompresji.")
    assert _evaluate(TASK, odp)[0] == 1.0
