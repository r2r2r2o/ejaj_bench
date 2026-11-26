"""ts-v-typ-znacznikowy — TypeScript: rozróżnienie dwóch identyfikatorów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="ts-v-typ-znacznikowy", domain="typescript", difficulty=4,
             title="TypeScript: rozróżnienie dwóch identyfikatorów",
             prompt=(
                 "Chcesz, by dwa identyfikatory będące napisami — jeden użytkownika, drugi "
                 "zamówienia — nie były wzajemnie przypisywalne. Opisz technikę i jej koszt."
             ),
             max_tokens=650,
             # F0475: przecięcie string & {brand} JEST podtypem string (spełnia
             # każdy człon) — odwrócenie tego kierunku to błąd. Strażnik zbija
             # tezę „brand nie przypisuje się do string".
             evaluator=reject_specific_claim(must_have([
                 ["brand", "branded", "opaque", "nominaln"],
                 ["&", "przecięc", "intersection"],
                 ["rzutowan", "rzut", "as UserId", "as OrderId"],
                 ["erased", "znik", "nie istnieje w runtime", "kasowan"],
                 ["walidacj", "sprawdza", "runtime"],
                 ["do string", "do napisu", "do gołego", "podtyp", "podzbior"],
             # Wzorce strażnika BEZ diakrytyków: body jest foldowane, wzorce nie.
             ]), ["nie jest przypisywaln\\w* do (golego |zwyklego |string|napisu)",
                   "nie przypisze\\w* do string", "ani do golego napisu",
                   "nie da sie przypisac do string", "nie mozna przypisac do string"]),
             solution=(
                 "Technika to typy ZNACZNIKOWE (branded, inaczej opaque): `type UserId = string & "
                 "{ readonly __brand: 'UserId' }`. Przecięcie (`&`) z fantomowym polem sprawia, że "
                 "`UserId` nie jest przypisywalny do `OrderId` — TS zachowuje się wtedy "
                 "NOMINALNIE między brandami. Ale uwaga na kierunek: brand JEST PODTYPEM gołego "
                 "napisu, więc `UserId` przypisze się DO STRING bez rzutowania (przecięcie "
                 "spełnia każdy człon); to goły napis nie spełnia brandu i wymaga RZUTOWANIA "
                 "(`as UserId`) w jednym, kontrolowanym miejscu. Koszt: znacznik istnieje tylko "
                 "w typach, jest ERASED w kompilacji i NIE ISTNIEJE W RUNTIME, więc poprawność "
                 "danych i tak musi sprawdzić WALIDACJA przy wejściu."
             ),
             expect="Branded types przez & z fantomowym polem; erased, wymaga rzutowania i walidacji.")
]


def fill() -> None:
    register(_T)
