"""java-h-klucz-w-zbiorze — Java: obiekt ginie w zbiorze po zmianie pola

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-h-klucz-w-zbiorze", domain="java", difficulty=3,
             tags=["edge"],
             title="Java: obiekt ginie w zbiorze po zmianie pola",
             prompt=(
                 "Obiekt wrzucony do zbioru opartego na skrócie przestaje być w nim znajdowany "
                 "po zmianie jednego z pól. Wyjaśnij, dlaczego tak się dzieje, i jak zbudować "
                 "typ, który jest bezpieczny jako element takiego zbioru."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["skrót", "skrot", "hash", "kubełek", "kubelek", "koszyk"],
                 ["zmian", "niemutowaln", "niezmien", "final", "modyfikow"],
                 ["equals", "równoś", "rownos", "porównan", "porownan"],
                 ["inny kubełek", "inny kubelek", "nie znajdz", "nie trafia", "znikną", "znikna"],
             ]),
             solution=(
                 "Zbiór najpierw liczy SKRÓT, żeby wybrać KUBEŁEK, a dopiero tam porównuje "
                 "przez EQUALS. Skrót zależy od wartości pól, więc po ZMIANIE pola obiekt "
                 "szuka się w INNYM KUBEŁKU niż ten, w którym leży — więc obiekt NIE ZOSTAJE "
                 "ZNALEZIONY (NIE TRAFIA do wyniku), choć wciąż jest w kolekcji. Zasada: klucz musi być "
                 "NIEMUTOWALNY — pola składowe finalne i niezmienne, a typ bez setterów. Jeśli "
                 "mutacja jest konieczna, trzeba najpierw usunąć obiekt, zmienić i wstawić "
                 "ponownie."
             ),
             expect="Skrót zależy od pola; po zmianie inny kubełek, więc brak trafienia. Klucz niemutowalny.")
]


def fill() -> None:
    register(_T)
