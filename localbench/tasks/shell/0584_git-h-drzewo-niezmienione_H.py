"""git-h-drzewo-niezmienione — Git: dwa commity o tej samej treści

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-h-drzewo-niezmienione", domain="git", difficulty=3, tags=["edge", "statyczna"],
             title="Git: dwa commity o tej samej treści",
             prompt=(
                 "Dwa commity w historii mają identyczne drzewo plików, a mimo to są osobnymi "
                 "wpisami. Wyjaśnij, co je różni, i kiedy to się zdarza."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rodzic", "parent", "poprzedni commit"],
                 ["metadan", "autor", "data", "wiadomość"],
                 ["hash", "skrót", "sha"],
                 ["amend", "rebase", "ponown", "pusty commit"],
             ]),
             solution=(
                 "Commit ustala tożsamość przez skrót z całej zawartości: DRZEWA plików, wskaźnika "
                 "na RODZICA i METADANYCH (autor, data, wiadomość). Ta sama treść plików, ale inny "
                 "rodzic albo inna data, daje inny HASH — stąd dwa osobne commity. Zdarza się to po "
                 "`amend` (nowa data, ten sam efekt plikowy), po `rebase` (nowy rodzic), przy "
                 "świadomym pustym commicie i przy ponownym zastosowaniu tego samego zestawu zmian "
                 "na innej podstawie."
             ),
             expect="Różni rodzic i metadane; hash liczy całość, nie tylko drzewo.")
]


def fill() -> None:
    register(_T)
