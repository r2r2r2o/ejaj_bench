"""vb-pulapka-on-error — VB.NET: pułapka On Error Resume Next (VB6 vs VB.NET)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-pulapka-on-error", domain="vbnet", kind="text", difficulty=2,
             tags=["statyczna", "edge"],
             title="VB.NET: pułapka On Error Resume Next (VB6 vs VB.NET)",
             prompt=("Kod przeniesiony z VB6 ma instrukcję, która po każdym błędzie przechodzi do "
                     "następnej linii, i po migracji do VB.NET zachowuje się inaczej. Wyjaśnij, "
                     "dlaczego to zły mechanizm, i pokaż, jak zastąpić go strukturą obsługi błędów."),
             max_tokens=1000,
             evaluator=must_have([
                 [["on error resume next", "resume next", "on error"]],
                 [["try", "catch", "finally"]],
                 [["wyjatek", "wyjątk", "exception", "blad", "błąd"]],
                 [["ukryw", "polkni", "połyka", "ignorow", "cich", "maskow"]],
             ]),
             expect="`On Error Resume Next` połyka każdy błąd i leci dalej — program działa z "
                    "niepoprawnym stanem, a błąd znajdujesz dopiero daleko od miejsca awarii. "
                    "W .NET zamień na `Try ... Catch ex As Exception ... Finally ... End Try`, "
                    "obsługując tylko spodziewane wyjątki i logując resztę.",
             solution="Resume Next połyka wszystkie błędy i ukrywa miejsce awarii — dane są dalej "
                      "przetwarzane w niepoprawnym stanie. Zamiana: Try / Catch ex As Exception / "
                      "Finally / End Try, łapać konkretne wyjątki, resztę logować i przerywać.")
]


def fill() -> None:
    register(_T)
