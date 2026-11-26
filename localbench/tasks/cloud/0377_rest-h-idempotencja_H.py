"""rest-h-idempotencja — REST: idempotencja a bezpieczeństwo (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-h-idempotencja", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="REST: idempotencja a bezpieczeństwo (hard)",
             prompt=(
                 "Rozważ pięć metod HTTP: pobieranie, tworzenie, zamiana całego zasobu, "
                 "usuwanie, częściowa modyfikacja.\n"
                 "a) Które nie zmieniają stanu serwera? Podaj ich nazwy.\n"
                 "b) Które dają ten sam stan przy wielokrotnym wywołaniu?\n"
                 "c) Czy drugie kryterium pociąga za sobą pierwsze? Uzasadnij przykładem."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["get i head", "get, head", "metody bezpieczn"],
                 ["zmienia stan", "bezpieczn", "nie zmieniaja"],
                 ["post", "patch"],
                 ["delete", "put"],
             ]),
             solution=(
                 'a) Bezpieczne (nie zmieniają stanu): GET, HEAD, OPTIONS.\n'
                 'b) Idempotentne: GET, HEAD, PUT, DELETE, OPTIONS. POST i PATCH nie są '
                 'idempotentne (POST tworzy nowy zasób przy każdym wywołaniu).\n'
                 'c) NIE — DELETE jest idempotentny, ale nie bezpieczny: zmienia stan '
                 '(usuwa zasób). Idempotencja znaczy „wielokrotne wywołanie daje ten sam '
                 'stan”, bezpieczeństwo — „w ogóle nie zmienia stanu”.'
             ),
             expect="Safe: GET/HEAD; idempotentne: +PUT/DELETE; DELETE idempotentny, ale nie safe.")
]


def fill() -> None:
    register(_T)
