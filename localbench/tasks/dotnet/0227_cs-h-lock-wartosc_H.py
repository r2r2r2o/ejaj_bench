"""cs-h-lock-wartosc — C#: `lock` na wartości, nie na obiekcie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-h-lock-wartosc", domain="csharp", difficulty=3, tags=["edge", "statyczna"],
             title="C#: `lock` na wartości, nie na obiekcie (hard)",
             prompt=(
                 "Kod robi `lock (this)` w jednej klasie i `lock (typeof(X))` w drugiej. "
                 "Wyjaśnij, dlaczego to ryzykowne i jak blokować poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["prywatn", "private", "osobny obiekt", "dedykowan", "obiekt blokady"],
                 ["wewnątrz", "zewnętrzn", "wołający", "klient", "inny kod", "nie kontrolujesz"],
                 ["typeof", "typ", "globaln", "proces", "appdomain", "wszystkie instancje"],
                 ["readonly", "deadlock", "zakleszcz"],
             ]),
             solution=(
                 "`lock (this)` blokuje na obiekcie, który widzi ZEWNĘTRZNY kod — wołający może "
                 "równie dobrze zablokować ten sam obiekt i doprowadzić do zakleszczenia. "
                 "`lock (typeof(X))` jest jeszcze gorszy: to blokada GLOBALNA dla całego typu "
                 "(wszystkie instancje, cały proces). Poprawnie: PRYWATNE, dedykowane pole "
                 "`private readonly object _sync = new();`."
             ),
             expect="Blokowanie na this/typeof jest podatne na zakleszczenie; użyj prywatnego readonly obiektu.")
]


def fill() -> None:
    register(_T)
