"""en-v-article-generic — English: generic reference and articles (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-v-article-generic", domain="angielski", difficulty=4,
             title="English: generic reference and articles (very hard)",
             prompt=(
                 "Three sentences with the same noun:\n"
                 "(1) „Lions are dangerous.” (2) „The lion is dangerous.” "
                 "(3) „A lion is dangerous.”\n"
                 "All three can talk about the whole kind rather than one animal. "
                 "Name the construction used in each and explain how meaning and naturalness "
                 "can depend on the predicate and context."
             ),
             max_tokens=650,
             evaluator=meaning_guard(must_have([
                 ["generic reference", "generyczn", "odniesieni ogóln", "odniesieni ogoln"],
                 ["zero article", "brak przedimka", "bez przedimka"],
                 ["definite article", "określon", "okreslon"],
                 ["indefinite article", "nieokreślon", "nieokreslon"],
                 ["species", "gatunek", "class", "klasa"],
             ]), 'generic'),
             solution=(
                 "All three can express GENERIC reference. (1) Bare plural with ZERO ARTICLE "
                 "often makes a general statement about members of a CLASS or SPECIES. "
                 "(2) A DEFINITE ARTICLE with a singular noun can refer to a kind. "
                 "(3) An INDEFINITE ARTICLE with a singular noun can make a characterizing "
                 "generalization about an arbitrary member, not just a definition. "
                 "The choice depends on CONTEXT and predicate: the forms have different "
                 "restrictions, so there is no universally applicable naturalness ranking."),
             expect="Bare plural, definite singular kind reference and indefinite singular characterizing generalization; context matters.")
]


def fill() -> None:
    register(_T)
