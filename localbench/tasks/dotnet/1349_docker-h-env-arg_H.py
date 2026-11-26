"""docker-h-env-arg — Docker: ARG a ENV (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-h-env-arg", domain="docker", difficulty=3, tags=["edge", "statyczna"],
             title="Docker: ARG a ENV (hard)",
             prompt=(
                 "Chcesz przekazać wersję aplikacji do budowania obrazu i mieć ją dostępną "
                 "w uruchomionym kontenerze. Wyjaśnij różnicę między `ARG` i `ENV` oraz co zostaje "
                 "w obrazie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tylko w czasie budowania", "czas budowania", "build-time", "nie jest dostępny w", "nie trafia do kontenera"],
                 ["runtime", "uruchomieni", "w kontenerze", "w czasie działania"],
                 ["histori", "warstw", "dokumentacj", "docker history", "inspekcj"],
                 ["przedefiniow", "nadpisz", "nadpisuje", "można zmienić", "moze zmienic", "podczas docker run"],
             ]),
             solution=(
                 "`ARG` istnieje TYLKO w czasie budowania i nie trafia do uruchomionego kontenera; "
                 "`ENV` jest zapisany w obrazie i widoczny w runtime. Wartości ARG zostają w "
                 "HISTORII obrazu (`docker history`), więc nie nadają się na sekrety. ENV można "
                 "PRZEDEFINIOWAĆ przy `docker run -e`, ARG — nie po zbudowaniu."
             ),
             expect="ARG tylko build-time (i w historii!), ENV w runtime i nadpisywalny przy run.")
]


def fill() -> None:
    register(_T)
