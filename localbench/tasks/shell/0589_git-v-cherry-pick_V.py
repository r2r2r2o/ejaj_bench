"""git-v-cherry-pick — Git: przenoszenie pojedynczych commitów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-v-cherry-pick", domain="git", difficulty=4,
             title="Git: przenoszenie pojedynczych commitów",
             prompt=(
                 "Chcesz przenieść jedną poprawkę z gałęzi wydania na gałąź główną, bez reszty zmian. "
                 "Opisz operację i problemy, które się z tym wiążą."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "kopi", "nowy skrót", "duplikat"],
                 ["konflikt", "rozwiązan"],
                 ["kontynu", "continue", "abort", "przerwij"],
                 ["-x", "źródł", "skąd", "referencj"],
                 ["zależ", "zależy od", "inny commit", "kolejność"],
             ]),
             solution=(
                 "Operacja tworzy NOWY COMMIT o tej samej treści, ale innym skrócie — to KOPIA, nie "
                 "przeniesienie, więc w historii pojawia się DUPLIKAT zmiany. Jeśli zmiana zależała "
                 "od innych commitów, trzeba je przenieść też, inaczej KONFLIKT albo błąd. Przy "
                 "konflikcie operację wstrzymuje się, a potem wznawia `--continue` albo odwołuje "
                 "`--abort`. Warto użyć `-x`, żeby w wiadomości zapisała się REFERENCJA do "
                 "oryginału — bez tego po miesiącach nie wiadomo, skąd zmiana przyszła."
             ),
             expect="Nowy commit, kopia i duplikat; konflikty, continue/abort, -x.")
]


def fill() -> None:
    register(_T)
