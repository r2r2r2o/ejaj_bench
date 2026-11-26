"""pl-h-aspekt — Polski: aspekt a czas teraźniejszy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-aspekt", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: aspekt a czas teraźniejszy (hard)",
             prompt=(
                 "Trzy formy: (1) „Piszę list.” (2) „Napiszę list.” (3) „Napisam list.”\n"
                 "Jedna jest niepoprawna. Wskaż którą, wyjaśnij mechanizm gramatyczny "
                 "i podaj, jak wyrazić zakończoną czynność trwającą w tej chwili."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["trzecie", "(3)"],
                 ["dokonan", "niedokonan"],
                 ["nie mają formy", "nie maja formy", "nie mają czasu", "nie maja czasu", "nie tworzą", "nie tworza"],
                 ["przyszł", "przyszly", "przeszł", "przeszl"],
             ]),
             solution=(
                 'Niepoprawne jest (3) „Napisam list.” — czasowniki DOKONANE nie mają '
                 'formy czasu teraźniejszego, bo dokonana czynność jest z natury '
                 'zakończona i nie może dziać się „teraz”. Aspekt dokonany ma tylko czas '
                 'przyszły („napiszę”) i przeszły („napisałem”). Zakończoną czynność '
                 'trwającą w tej chwili wyraża czas teraźniejszy czasownika '
                 'NIEDOKONANEGO („piszę”) albo konstrukcja z „już” („już napisałem”).'
             ),
             expect="(3) błędne — aspekt dokonany nie ma czasu teraźniejszego.")
]


def fill() -> None:
    register(_T)
