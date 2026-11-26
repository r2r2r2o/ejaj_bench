"""debug-v-stan-wspoldzielony — Debug: dwie funkcje psują sobie dane (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-v-stan-wspoldzielony", domain="debug", difficulty=4, tags=["statyczna"],
             title="Debug: dwie funkcje psują sobie dane (very hard)",
             prompt=(
                 "Wywołanie funkcji pomocniczej zmienia listę wywołującego, choć „nie powinno”. "
                 "Jak znaleźć sprawcę i jak zapobiec na przyszłość?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["ta sama referencja", "ta samą referencję", "współdziel", "wspoldziel", "alias", "nie kopia"],
                 ["mutacj", "mutuje", "modyfikuje w miejscu", "in place", "append", "sort("],
                 ["kopia", "copy", "deepcopy", "list(", "tuple("],
                 ["id(", "identyfik", "referencj", "operator is", "ta sama referencja"],
                 ["kontrakt", "dokumentacj", "dokumentuj", "typy niemutowaln", "nie mutuj"],
             ]),
             solution=(
                 "Najczęściej to ALIAS: funkcja dostała TĘ SAMĄ REFERENCJĘ (nie kopię), więc "
                 "MUTUJE dane wołującego w miejscu (`append`, `sort`, przypisanie do elementu). "
                 "Diagnostyka: porównać `id()` przed i po, sprawdzić, czy argument nie jest tym "
                 "samym obiektem co źródło. Poprawka: pracować na KOPII (`copy()`, `deepcopy`) "
                 "albo w ogóle nie mutować (zwracać nową kolekcję). Docelowo: KONTRAKT w "
                 "dokumentacji i typy NIEMUTOWALNE tam, gdzie się da."
             ),
             expect="Alias + mutacja w miejscu; kopiuj lub nie mutuj, dokumentuj kontrakt.")
]


def fill() -> None:
    register(_T)
