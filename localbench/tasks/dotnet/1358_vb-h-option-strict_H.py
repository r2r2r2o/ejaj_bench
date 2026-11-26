"""vb-h-option-strict — VB.NET: Option Strict i zawężanie typów

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-h-option-strict", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: Option Strict i zawężanie typów",
             prompt=(
                 "Plik VB.NET ma na górze `Option Strict Off`. Kod przypisuje wynik funkcji "
                 "zwracającej `Object` do zmiennej `Integer` i działa, dopóki nie trafi tam napis. "
                 "Wyjaśnij, co się wtedy stanie i jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["invalidcastexception", "invalidcast", "cast"],
                 ["konwersj", "conversion", "cint", "ctype"],
                 ["opcja strict", "option strict on", "strict on"],
                 ["późn", "late bind", "wczesn", "early bind"],
                 ["runtime", "w czasie wykonania", "wykonani"],
             ]),
             solution=(
                 "Przy `Option Strict Off` kompilator wstawia KONWERSJĘ w czasie wykonania "
                 "(late binding), więc błąd nie wychodzi przy kompilacji — dopiero w RUNTIME "
                 "pojawia się `InvalidCastException`, gdy w Object jest napis. Naprawa: włączyć "
                 "`Option Strict On` (early binding, sprawdzanie w kompilacji) i jawnie konwertować "
                 "przez `CInt`/`CType`/`Integer.TryParse`, obsługując przypadek niepowodzenia. "
                 "Wtedy błąd typu widać od razu, a nie po wdrożeniu."
             ),
             expect="InvalidCastException w runtime; Option Strict On + jawna konwersja.")
]


def fill() -> None:
    register(_T)
