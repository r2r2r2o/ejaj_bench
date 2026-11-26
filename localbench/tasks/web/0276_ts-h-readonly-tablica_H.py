"""ts-h-readonly-tablica — TypeScript: readonly i płytkość ochrony

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-h-readonly-tablica", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: readonly i płytkość ochrony",
             prompt=(
                 "Funkcja ma nie modyfikować przekazanej tablicy. Zapisz sygnaturę i wyjaśnij, "
                 "dlaczego to nie chroni przed zmianą zawartości obiektów w środku."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["readonly", "readonlyarray"],
                 ["płytk", "shallow"],
                 ["wewnątrz", "element", "referencj"],
                 ["kopia", "spread", "skopiuj", "deep"],
             ]),
             solution=(
                 "Sygnatura: `function f(items: readonly T[]): void` — albo `ReadonlyArray<T>`. "
                 "Ochrona jest PŁYTKA: blokuje `push`, `sort` i przypisanie elementu po indeksie, "
                 "ale obiekt WEWNĄTRZ tablicy jest tą samą REFERENCJĄ, więc zmiana jego pola "
                 "skompiluje się bez błędu. Chcesz pełnej ochrony — użyj `readonly` także w typie "
                 "ELEMENTU (albo `as const`) lub zrób KOPIĘ (spread) i pracuj na niej; przy "
                 "zagnieżdżonych strukturach potrzebna jest kopia DEEP."
             ),
             expect="readonly T[] chroni płytko; elementy to te same referencje.")
]


def fill() -> None:
    register(_T)
