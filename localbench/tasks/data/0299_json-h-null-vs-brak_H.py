"""json-h-null-vs-brak — JSON: null a brak klucza (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-null-vs-brak", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON: null a brak klucza (hard)",
             prompt=(
                 "Oba obiekty: `{\"a\": null}` i `{}`.\n"
                 "a) Czym się różnią semantycznie?\n"
                 "b) Co zwróci `obj.get(\"a\")` w Pythonie w obu przypadkach?\n"
                 "c) Kiedy różnica ma znaczenie praktyczne?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["klucz istnieje", "klucz jest", "z kluczem", "ma klucz", "klucz \"a\"",
                  "klucz a", "brak klucza", "nie ma klucza"],
                 ["none", "null"],
                 ["patch", "aktualizacj", "aktualizacja", "merge", "nadpisa"],
                 ["brak", "nieobecn", "usun"],
             ]),
             solution=(
                 'a) `{"a": null}` ma klucz `a` o wartości null (jawna informacja „brak '
                 'wartości”); `{}` nie ma klucza wcale (informacja nieobecna).\n'
                 'b) `obj.get("a")` zwraca `None` w OBU przypadkach — dlatego łatwo '
                 'pomylić te sytuacje.\n'
                 'c) Różnica ma znaczenie przy aktualizacjach typu merge/patch: `null` '
                 'może znaczyć „wyczyść pole”, a brak klucza „nie zmieniaj”. W JSON '
                 'Merge Patch (RFC 7386) `null` USUWA pole.'
             ),
             expect="Klucz istnieje vs nie; get() daje None w obu; znaczenie przy patch/merge.")
]


def fill() -> None:
    register(_T)
