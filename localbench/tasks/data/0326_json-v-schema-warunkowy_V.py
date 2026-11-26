"""json-v-schema-warunkowy — JSON Schema: wymagalność warunkowa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-v-schema-warunkowy", domain="json", difficulty=4,
             title="JSON Schema: wymagalność warunkowa",
             prompt=(
                 "Opisz schemat obiektu, w którym jedno pole jest obowiązkowe tylko przy konkretnej "
                 "wartości innego pola, a nieznane pola mają być odrzucane. Wskaż też pułapkę "
                 "związaną z łączeniem schematów."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["if", "then", "else"],
                 ["required"],
                 ["additionalproperties", "additional properties"],
                 ["allof", "anyof", "oneof"],
                 ["unevaluatedproperties", "draft 2019", "draft 2020"],
             ]),
             solution=(
                 "Wymagalność warunkową wyraża się przez `if` / `then` / `else`: w `if` opisujemy "
                 "warunek na polu sterującym, w `then` listę `required` dla pól obowiązkowych. "
                 "Odrzucanie nieznanych pól to `additionalProperties: false`. Pułapka: gdy schemat "
                 "składasz przez `allOf`, każda gałąź widzi tylko własne właściwości, więc "
                 "`additionalProperties: false` w jednej z nich odrzuci pola zdefiniowane w innej. "
                 "Ratunkiem jest `unevaluatedProperties: false` (draft 2019-09 i nowsze), albo "
                 "trzymanie całego obiektu w jednym schemacie z `anyOf`/`oneOf`."
             ),
             expect="if/then/else + required; allOf psuje, ratuje unevaluatedProperties.")
]


def fill() -> None:
    register(_T)
