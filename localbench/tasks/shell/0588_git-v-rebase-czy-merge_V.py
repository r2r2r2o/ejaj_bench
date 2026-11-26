"""git-v-rebase-czy-merge — Git: scalanie czy przenoszenie na nową podstawę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-v-rebase-czy-merge", domain="git", difficulty=4,
             title="Git: scalanie czy przenoszenie na nową podstawę",
             prompt=(
                 "Dwie gałęzie rozjechały się, a zespół nie może się zdecydować, którą metodę "
                 "połączenia wybrać. Opisz konsekwencje obu i kiedy która jest właściwa."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "commit scalaj", "merge commit", "dwa rodzic"],
                 ["histori", "liniow", "rozgałęzion"],
                 ["przepis", "nowe skróty", "zmienia hash", "hash"],
                 ["wypchnięt", "współdzielon", "publiczn", "inni"],
                 ["konflikt", "rozwiązan", "konflikt"],
             ]),
             solution=(
                 "Scalanie tworzy NOWY COMMIT SCALAJĄCY z DWOMA RODZICAMI — historia pokazuje "
                 "faktyczne rozgałęzienie, nic nie jest przepisywane. Przenoszenie na nową podstawę "
                 "PRZEPISUJE commity: powstają nowe o zmienionych SKRÓTACH, a historia staje się "
                 "LINIOWA. Kluczowa różnica praktyczna: rebase na gałęzi już WYPCHNIĘTEJ i "
                 "WSPÓŁDZIELONEJ psuje pracę INNYM, bo ich historia rozjeżdża się z nową. Dlatego "
                 "rebase stosuje się do gałęzi lokalnych i przed wypchnięciem, a merge — do gałęzi "
                 "publicznych. W obu metodach KONFLIKTY rozwiązuje się tak samo, ręcznie."
             ),
             expect="Merge = commit z dwoma rodzicami; rebase przepisuje skróty, tylko lokalnie.")
]


def fill() -> None:
    register(_T)
