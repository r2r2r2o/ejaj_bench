"""ds-trie — Struktury: drzewo trie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="ds-trie", domain="struktury_danych", difficulty=2, lang="pl",
         title="Struktury: drzewo trie",
         prompt=("Do czego służy drzewo trie (prefiksowe) i jaka jest złożoność wyszukania słowa o długości d? "
                 "Format: `Złożoność: O(...)` + jedno zdanie zastosowania."),
         max_tokens=300,
         evaluator=kw([("złożoność", ["o(d)", "o(dług", "o(dlug", "długoś", "dlugos", "liniow"]),
                       ("zastosowanie", ["prefiks", "autouzupełn", "autouzupeln", "słownik", "slownik",
                                         "podpowied", "wyszukiwan", "t9"])]),
         expect="Złożoność O(d) — zależy od długości słowa, nie od liczby słów; używa się jej do "
                "autouzupełniania (prefiksy) i słowników.")
]


def fill() -> None:
    register(_T)
