"""alg-v-planowanie-przerwania — Algorytmy: najwięcej zadań bez kolizji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-planowanie-przerwania", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: najwięcej zadań bez kolizji",
             prompt=(
                 "Masz listę zadań z dwoma znacznikami czasu; trzeba wybrać jak najwięcej zadań, "
                 "które się nie nakładają. Wyjaśnij, po jakim kryterium sortować i dlaczego dwa "
                 "inne naturalne kryteria zawodzą."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zakończen", "zakonczen", "końca", "konca", "finish"],
                 ["rosnąco", "rosnaco", "po zakończeniu", "po zakonczeniu", "finish"],
                 ["najkrótsz", "najkrotsz", "czas trwania", "długości", "dlugosci"],
                 ["najwcześniej zaczyna", "najwczesniej zaczyna", "startu", "rozpoczęcia"],
                 ["kontrprzykład", "kontrprzyklad", "gorszy", "nie optymaln", "zawodzi"],
             ]),
             solution=(
                 "Sortujemy ROSNĄCO po CZASIE ZAKOŃCZENIA i bierzemy zachłannie każde zadanie, "
                 "które STARTUje nie wcześniej niż koniec poprzedniego. Kryterium NAJKRÓTSZY CZAS "
                 "TRWANIA zawodzi, bo krótkie zadanie może blokować kilka dłuższych; kryterium "
                 "NAJWCZEŚNIEJSZY START też zawodzi — wcześnie zaczęte zadanie potrafi zajmować "
                 "cały horyzont. Kontrprzykłady pokazują, że tylko kolejność po zakończeniu daje "
                 "optimum."
             ),
             expect="Sortowanie po czasie zakończenia; start i czas trwania dają gorszy wynik.")
]


def fill() -> None:
    register(_T)
