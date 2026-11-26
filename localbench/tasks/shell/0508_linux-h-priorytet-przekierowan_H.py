"""linux-h-priorytet-przekierowan — Linux: kolejność przekierowań i deskryptorów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.shard07_review import redirection

_T: list[Task] = [
    Task(key="linux-h-priorytet-przekierowan", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: kolejność przekierowań i deskryptorów",
             prompt=(
                 "Polecenie ma zapisać jednocześnie komunikaty zwykłe i błędy do jednego pliku. "
                 "Dwie wersje wyglądają podobnie, ale dają różne efekty. Wyjaśnij różnicę."
             ),
             max_tokens=650,
             evaluator=redirection(must_have([
                 ["kolejność", "kolejnoś", "od lewej", "najpierw"],
                 ["2>&1", "duplikuje", "kopiuje deskryptor", "wskazuje na"],
                 ["&>", "oba strumienie", "wszystko do pliku"],
                 ["ekran", "terminale", "stdout", "stderr"],
             ])),
             solution=(
                 "Znaczenie ma KOLEJNOŚĆ i to, co dokładnie robi `2>&1`: to nie „sklejenie treści”, "
                 "a skopiowanie bieżącego celu deskryptora 1 na miejsce deskryptora 2. W zapisie "
                 "`cmd >plik 2>&1` najpierw 1 wskazuje plik, potem 2 przejmuje ten sam cel — oba "
                 "strumienie idą do pliku. W odwrotnej kolejności `cmd 2>&1 >plik` deskryptor 2 "
                 "zostaje przy EKRANIE (bo 1 jeszcze celował w terminal), a do pliku trafia tylko "
                 "stdout. Skrót `&>` robi oba przekierowania naraz i jest bezpieczniejszy."
             ),
             expect="2>&1 kopiuje cel deskryptora; kolejność decyduje, gdzie trafia stderr.")
]


def fill() -> None:
    register(_T)
