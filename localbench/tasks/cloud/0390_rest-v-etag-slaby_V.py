"""rest-v-etag-slaby — ETag: słaby vs silny i Vary

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="rest-v-etag-slaby", domain="rest", difficulty=4,
             title="ETag: słaby vs silny i Vary",
             prompt=(
                 "Serwer zwraca `ETag: W/\"v1\"` oraz `Vary: Accept-Encoding`. Klient używa tego "
                 "ETaga w warunku zapisu. Wyjaśnij, dlaczego to zestawienie jest ryzykowne i co "
                 "trzeba zmienić, by warunkowy zapis był bezpieczny."
             ),
             max_tokens=1150,
             # F0491: słaby walidator NIE PRZECHODZI porównania silnego — zgodny
             # serwer ODRZUCA taki If-Match (412), a nie „przepuszcza mimo zmiany".
             evaluator=reject_specific_claim(must_have([
                 ["słab", "weak", "w/"],
                 ["bajt", "byte", "identyczn", "znak w znak"],
                 ["if-match", "if-match"],
                 ["silny", "strong"],
                 ["vary", "accept-encoding", "kompresj", "gzip"],
                 ["odrzuc", "412", "precondition", "nie przejdzie", "odmówi"],
             ]), ["warunek przejdzie", "przejdzie mimo", "lost update",
                   "utraconej aktualizacji", "utracona aktualizacja",
                   "nadpisze sie nawzajem", "przepuszcza mimo zmiany"]),
             solution=(
                 "ETag ze słabym walidatorem (W/) oznacza, że zasób jest równoważny SEMANTYCZNIE, "
                 "ale nie musi być identyczny BAJT W BAJT — a `If-Match` wymaga porównania SILNEGO. "
                 "Konsekwencja przy zgodnym serwerze: warunek ze słabym walidatorem NIE PRZEJDZIE "
                 "i serwer go ODRZUCI (412 Precondition Failed) — zapisy będą się sypać, zamiast "
                 "być cicho akceptowane. Naprawa: do warunkowego zapisu wysyłać SILNY ETag. Drugi "
                 "problem to `VARY: Accept-Encoding`: ten sam zasób może przyjść w innej KOMPRESJI, "
                 "więc każda reprezentacja (gzip i tożsamość) potrzebuje WŁASNEGO silnego walidatora, "
                 "inaczej klient porówna wersje z różnych reprezentacji."
             ),
             expect="Słaby ETag nie przechodzi If-Match (412); Vary wymaga osobnych silnych walidatorów.")
]


def fill() -> None:
    register(_T)
