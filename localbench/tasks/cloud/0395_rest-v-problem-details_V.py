"""rest-v-problem-details — REST: jednolity format błędów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-v-problem-details", domain="rest", difficulty=4,
             title="REST: jednolity format błędów",
             prompt=(
                 "Klient potrzebuje jednolitego formatu błędów z informacją, które pole jest złe. "
                 "Opisz strukturę odpowiedzi i dobór kodów."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["application/problem+json", "problem+json", "rfc 9457", "rfc 7807"],
                 ["type", "\"title\"", "detail", "instance"],
                 ["422", "unprocessable"],
                 ["errors", "lista błęd", "tablic"],
                 ["400", "bad request", "walidacj"],
             ]),
             solution=(
                 "Standardem jest `application/problem+json` z RFC 9457 (wcześniej 7807) i polami "
                 "`type` (URI klasy problemu), `title` (krótki opis), `detail` (szczegóły tej "
                 "instancji) oraz `instance` (identyfikator zdarzenia do korelacji w logach). Do "
                 "tego rozszerzenie `errors`: tablica obiektów z nazwą pola, kodem i komunikatem. "
                 "Kody: `400 Bad Request` dla błędu składni lub złego żądania, `422 Unprocessable "
                 "Content` dla danych składniowo poprawnych, ale odrzuconych przez WALIDACJĘ "
                 "biznesową. Ten sam kształt dla wszystkich błędów pozwala klientowi obsłużyć je "
                 "jednym kodem."
             ),
             expect="problem+json z type/title/detail/instance + errors; 400 vs 422.")
]


def fill() -> None:
    register(_T)
