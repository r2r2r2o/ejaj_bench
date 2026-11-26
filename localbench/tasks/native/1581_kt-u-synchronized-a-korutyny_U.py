"""kt-u-synchronized-a-korutyny — Kotlin: `synchronized` w korutynie blokuje wątek (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kt-u-synchronized-a-korutyny', domain='kotlin',
             difficulty=5,
             tags=[],
             title='Kotlin: `synchronized` w korutynie blokuje wątek (U)',
             prompt='Funkcja suspendująca wykonuje operację wejścia/wyjścia pod blokadą i aplikacja przestaje odpowiadać. Dlaczego w korutynach to szczególnie groźne?',
             max_tokens=1100,
             evaluator=must_have([
                 ['blokuje wątek', 'blokuje watek', 'zablokuje wątek'],
                 ['mutex', 'withlock', 'zawiesza korutynę'],
                 ['wiele korutyn', 'obsługiwać wiele', 'stoją'],
                 ['zawęzić sekcję', 'zawezic sekcje', 'nie trzymać blokady', 'niweczy'],
             ]),
             solution='Blokada typu synchronized ZABLOKUJE WĄTEK, na którym korutyna jest uruchomiona — a wątek może obsługiwać wiele KORUTYN, więc wszystkie stoją. Gdy w sekcji krytycznej jest operacja WEJŚCIA/WYJŚCIA, blokada trwa długo i wątek nie może przejść do innych zadań, co niweczy cały sens korutyn. Poprawka: użyć MUTEX z biblioteki korutyn, która ZAWIESZA korutynę, a nie wątek, i nie trzymać blokady podczas operacji I/O (zawęzić sekcję do zmiany stanu). Zasada: w świecie korutyn blokowanie wątku jest błędem, nawet jeśli kod „wygląda” poprawnie.')
]


def fill() -> None:
    register(_T)
