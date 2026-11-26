"""rest-h-cache-control — REST: buforowanie odpowiedzi

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-cache-control", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: buforowanie odpowiedzi",
             prompt=(
                 "Endpoint zwraca dane, które zmieniają się rzadko. Opisz nagłówki sterujące "
                 "buforowaniem i wskaż błąd, który powoduje serwowanie nieaktualnych danych."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["cache-control", "max-age"],
                 ["no-store", "no-cache", "private", "public"],
                 ["etag", "last-modified"],
                 ["304", "not modified", "nieaktualn", "przestarza"],
             ]),
             solution=(
                 "Podstawą jest `Cache-Control` z `max-age` (jak długo wolno trzymać odpowiedź) oraz "
                 "`public`/`private` (czy mogą buforować pośrednicy). Dane wrażliwe: `private, "
                 "no-store`. Drugi filar to walidatory `ETag` albo `Last-Modified`: klient pyta "
                 "warunkowo, a serwer odpowiada `304 Not Modified` bez ciała, gdy nic się nie "
                 "zmieniło. Typowy błąd to włączone `no-cache` przy założeniu, że wyłącza "
                 "buforowanie — ono tylko wymusza rewalidację, więc odpowiedź wciąż może być "
                 "przestarzała, jeśli serwer błędnie potwierdzi ważność."
             ),
             expect="Cache-Control max-age + ETag/304; no-cache znaczy rewaliduj.")
]


def fill() -> None:
    register(_T)
