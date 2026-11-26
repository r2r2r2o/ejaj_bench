"""k8s-v-trwalosc-danych — Kubernetes: dane zniknęły po przesunięciu zasobu na inny węzeł

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="k8s-v-trwalosc-danych", domain="kubernetes", difficulty=4,
             tags=["statyczna"],
             title="Kubernetes: dane zniknęły po przesunięciu zasobu na inny węzeł",
             prompt=(
                 "Aplikacja zapisywała pliki lokalnie i po restarcie na innym węźle plików nie "
                 "było. Wyjaśnij, dlaczego tak się dzieje, i opisz dwa różne sposoby "
                 "zapewnienia trwałości."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ulotn", "efemeryczn", "lokalny", "ginie", "przepada", "nowy węzeł", "nowy wezel"],
                 ["wolumen", "volume", "montowan", "trwały", "trwaly", "podłącz", "podlacz"],
                 ["twierdzen", "trwałość", "trwalosc", "persistent", "pv", "pvc", "żądanie", "zadanie"],
                 ["współdziel", "wspoldziel", "wiele kopii", "wielu zasob", "dostęp", "dostep", "tryb", "jednocześnie", "jednoczesnie"],
             ]),
             solution=(
                 "System plików kontenera jest ULOTNY i ginie razem z zasobem — a przy restarcie "
                 "zasób powstaje na NOWYM WĘŻLE, więc nawet pliki zapisane na hoście by przepadły. "
                 "Dwa sposoby: (1) WOLUMEN trwały podłączany do zasobu, z TWIERDZENIEM/ŻĄDANIEM "
                 "określającym rozmiar i tryb dostępu — dane przeżywają restart, ale wolumen "
                 "zwykle przypina się do jednej strefy i jeden zasób zapisuje; (2) MAGAZYN "
                 "obiektowy albo usługa sieciowa — lepsza dla WSPÓŁDZIELENIA przez WIELE KOPII. "
                 "Wybór zależy od wzorca dostępu: plikowa baza wymaga jednego zapisującego, a "
                 "pliki tymczasowe mogą w ogóle nie wymagać trwałości. Częsty błąd: montowanie "
                 "wolumenu w katalogu, w którym obraz miał dane startowe — montowanie PRZESŁANIA "
                 "zawartość obrazu i aplikacja nie znajduje plików."
             ),
             expect="System plików kontenera jest ulotny; trwały wolumen albo magazyn sieciowy, zależnie od wzorca dostępu.")
]


def fill() -> None:
    register(_T)
