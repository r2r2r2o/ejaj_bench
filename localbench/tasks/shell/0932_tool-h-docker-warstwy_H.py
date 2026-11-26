"""tool-h-docker-warstwy — Narzędzia: kolejność warstw obrazu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-h-docker-warstwy", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: kolejność warstw obrazu",
             prompt=(
                 "Obraz buduje się wolno przy każdym commicie, choć zmienia się tylko kod "
                 "aplikacji. Wyjaśnij przyczynę i podaj poprawkę."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["warstw", "layer"],
                 ["uniewaznia", "unieważnia", "invalidate", "przestaje pasować", "cache"],
                 ["kopiowan", "copy", "skopiuj"],
                 ["najpierw", "kolejność", "przenieś na koniec"],
             ]),
             solution=(
                 "Każda instrukcja tworzy WARSTWĘ i dopóki jej wejście się nie zmieni, wyniki idą "
                 "z pamięci podręcznej. Skopiowanie całego katalogu z kodem jako jedna z pierwszych "
                 "instrukcji UNIEWAŻNIA tę warstwę i wszystko po niej za każdym razem, gdy zmieni "
                 "się choć jeden plik. Poprawka: KOPIUJ najpierw tylko plik z zależnościami i "
                 "wykonaj instalację, a resztę przenieś NA KONIEC — wtedy instalacja zależności "
                 "zostaje w pamięci i powtarza się jedynie tania końcówka."
             ),
             expect="Warstwy unieważniane po kolei; manifest przed kodem źródłowym.")
]


def fill() -> None:
    register(_T)
