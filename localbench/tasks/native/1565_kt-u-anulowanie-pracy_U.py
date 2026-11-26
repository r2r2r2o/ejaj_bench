"""kt-u-anulowanie-pracy — Kotlin: anulowane zadanie dalej pracuje i pisze do bazy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-u-anulowanie-pracy", domain="kotlin", difficulty=5,
             title="Kotlin: anulowane zadanie dalej pracuje i pisze do bazy",
             prompt=(
                 "Zadanie anulowane przez użytkownika nie kończy się: dalej wysyła żądania i "
                 "zapisuje dane. Opisz, jak działa anulowanie w tym modelu współbieżności i jak "
                 "zaprojektować pracę, która naprawdę się zatrzymuje."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["współprac", "wspolprac", "kooperacyjn", "punkt kontroln", "sprawdza", "sprawdzenie", "flaga"],
                 ["zawieszaln", "suspend", "wstrzym", "cancel", "anulow"],
                 ["wychwy", "przechwyc", "catch", "połknięt", "polkniet", "nie rzucaj ponownie", "wyjątek"],
                 ["blokuj", "synchroniczn", "nie da się przerwać", "nie da sie przerwac", "przerwanie", "transakcj"],
                 ["sprząt", "sprzat", "finally", "zwolnij", "zasob", "zasob", "zamknij", "posprzątaj", "posprzataj"],
             ]),
             solution=(
                 "Anulowanie jest WSPÓŁPRACUJĄCE (kooperacyjne): ustawia stan, ale kod musi "
                 "SAM sprawdzić anulowanie. Sprawdzają je funkcje ZAWIASZALNE w punktach "
                 "wstrzymania, więc pętla obliczeniowa bez wstrzymań NIE ZAUWAŻY anulowania — "
                 "trzeba w niej jawnie sprawdzać stan (punkt KONTROLNY). Drugi problem: praca "
                 "BLOKUJĄCA (synchroniczne operacje wejścia–wyjścia, długie wywołanie "
                 "biblioteki) też nie da się przerwać, bo nie ma punktu wstrzymania. Trzeci, "
                 "najgorszy: WYCHWYCENIE wyjątku anulowania i POŁKNIĘCIE go — wtedy zadanie "
                 "uważa, że wszystko w porządku, i leci dalej. Zasady: nie łapać wyjątku "
                 "anulowania (albo rzucić ponownie po SPRZĄTANIU), sprzątać w bloku "
                 "wykonywanym zawsze (finally/odpowiednik), a zapisy robić idempotentnie, żeby "
                 "przerwanie w połowie nie zostawiło niespójności."
             ),
             expect="Anulowanie kooperacyjne, punkty kontrolne w pętli, nie połykać wyjątku, sprzątanie w finally.")
]


def fill() -> None:
    register(_T)
