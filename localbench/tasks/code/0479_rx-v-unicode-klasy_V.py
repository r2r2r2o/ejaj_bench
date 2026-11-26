"""rx-v-unicode-klasy — Regex: litery spoza alfabetu łacińskiego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-v-unicode-klasy", domain="regex", difficulty=4,
             title="Regex: litery spoza alfabetu łacińskiego",
             prompt=(
                 "Wzorzec `[a-z]` nie łapie polskich znaków ani cyrylicy. Opisz, jak pisać klasy "
                 "znaków niezależne od alfabetu i czego pilnować."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["unicode", "\\p{", "właściwość", "property"],
                 ["p{l}", "p{L}", "litera", "letter"],
                 ["flag", "tryb", "opcj"],
                 ["diakrytyk", "ogonk", "znaki narodow", "łacińs"],
                 ["normalizacj", "nfc", "nfd", "złożon"],
             ]),
             solution=(
                 "Zakres `[a-z]` obejmuje wyłącznie małe litery łacińskie bez DIAKRYTYKÓW, więc "
                 "polskie znaki i CYRYLICA wypadają. Trzeba użyć klas UNICODE opartych na "
                 "właściwościach, czyli `\\p{L}` (dowolna LITERA) albo `\\p{Script=Latin}`, i "
                 "włączyć odpowiedni TRYB/flaggę Unicode w silniku — bez niej klasy działają "
                 "bajtowo. Osobna pułapka: te same znaki mogą być zapisane jako znak złożony albo "
                 "para znaków, więc przed porównaniem warto ujednolicić NORMALIZACJĘ (NFC/NFD)."
             ),
             expect="\\p{L} z flagą Unicode; normalizacja NFC/NFD.")
]


def fill() -> None:
    register(_T)
