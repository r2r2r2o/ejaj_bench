"""json-v-merge-patch-null — Merge Patch: null, rekurencja i tablice

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="json-v-merge-patch-null", domain="json", difficulty=4,
             title="Merge Patch: null, rekurencja i tablice",
             prompt=(
                 "Dokument docelowy: `{\"a\": {\"x\": 1, \"y\": 2}, \"b\": [1, 2]}`. Łatka: "
                 "`{\"a\": {\"x\": null}, \"b\": [3], \"c\": 5}`. Opisz krok po kroku, jak zmieni się "
                 "dokument, i wyjaśnij, dlaczego łatka NIE realizuje wszystkich oczekiwań intuicji."
             ),
             max_tokens=650,
             # F0481: „null usuwa" tylko jako wartość POLA w obiekcie łatki —
             # null na ROOT zastępuje cały dokument, a w tablicy-podmianie
             # zostaje zwykłym elementem.
             evaluator=reject_specific_claim(must_have([
                 ["rekurencyjnie", "łączy", "zagnieżdż"],
                 ["y\": 2", "y\":2", "\"y\"", "y pozostaje", "y zostaje"],
                 ["tablic", "array jest warto", "całkowicie zast", "zastępowan"],
                 ["c\": 5", "\"c\"", "nowy klucz"],
                 ["null usuwa", "usunięcie klucza", "usuwa klucz"],
                 ["root", "korzeń", "korzen", "cały dokument", "caly dokument",
                  "zostaje elementem", "elementem tablicy", "w tablicy"],
             ]), ["null nigdy", "null zawsze usuwa", "zawsze usuniecie",
                   "zawsze usunięcie", "kazdy null usuwa", "każdy null usuwa"]),
             solution=(
                 "Patch przetwarzamy REKURENCYJNIE, klucz po kluczu. Dla `a` zagnieżdżony obiekt "
                 "łączy się z istniejącym: `x` ustawione na null, więc klucz `x` znika, a `y` "
                 "pozostaje równe 2. Dla `b` łatka podaje tablicę, a tablica jest wartością "
                 "atomową — cały array zostaje więc całkowicie zastąpiony przez `[3]`. Klucz `c` "
                 "nie istniał, więc powstaje nowy klucz `c: 5`. Zakres reguły: null usuwa klucz "
                 "tylko jako wartość POLA w obiekcie łatki. Dwa wyjątki: null na ROOT zastępuje "
                 "CAŁY DOKUMENT (nie usuwa wszystkiego po kolei), a null wewnątrz tablicy "
                 "będącej podmienianą wartością ZOSTAJE ELEMENTEM tej tablicy."
             ),
             expect="Rekurencyjne łączenie, null usuwa klucz, tablica jest zastępowana w całości.")
]


def fill() -> None:
    register(_T)
