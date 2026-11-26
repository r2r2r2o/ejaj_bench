"""android-v-nawigacja-backstack — Android: stos nawigacji po powiadomieniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-v-nawigacja-backstack", domain="android", difficulty=4,
             tags=["statyczna"],
             title="Android: stos nawigacji po powiadomieniu",
             prompt=(
                 "Po kliknięciu powiadomienia otwiera się ekran szczegółów, a przycisk wstecz "
                 "zamyka całą aplikację zamiast wrócić do listy. Wyjaśnij przyczynę i podaj dwa "
                 "poprawne rozwiązania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stos", "back stack", "backstack", "stos nawigacj"],
                 ["pusty", "brak wpis", "nie ma listy", "nie zbudowan"],
                 ["taskstackbuilder", "task stack", "syntetyczn", "synthetic", "parent activity"],
                 ["deeplink", "deep link", "nawigacj", "nav graph", "graph"],
                 ["flag", "clear_task", "reorder", "nowe zadanie"],
             ]),
             solution=(
                 "Powiadomienie startuje ekran bezpośrednio, więc BACK STACK jest PUSTY — nie ma "
                 "na nim listy, do której można wrócić, a wstecz zamyka zadanie. Rozwiązanie "
                 "pierwsze: TASKSTACKBUILDER (albo atrybut PARENT ACTIVITY z syntetycznym stosem) "
                 "buduje STOS nadrzędny, więc wstecz prowadzi przez listę. Drugie: DEEP LINK w "
                 "NAV GRAPH z zadeklarowanym stosem — nawigacja odtwarza ścieżkę. Można też użyć "
                 "FLAG typu CLEAR_TASK, ale sam FLAG nie zbuduje brakujących ekranów."
             ),
             expect="Pusty back stack; TaskStackBuilder, parent activity albo deep link z grafem.")
]


def fill() -> None:
    register(_T)
