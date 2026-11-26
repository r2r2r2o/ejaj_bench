"""linux-stderr — Linux: przekierowania strumieni

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-stderr", domain="linux", difficulty=2, lang="pl",
         title="Linux: przekierowania strumieni",
         prompt=("Wyjaśnij, co robi `2>&1` i jakie znaczenie ma kolejność w `cmd > out.log 2>&1`. "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("2>&1", ["2>&1", "stderr na stdout", "błędy na standardowe wyjście",
                                 "bledy na standardowe wyjscie", "deskryptor 2"]),
                       ("kolejność", ["kolejno", "najpierw", "przed", "najpierw przekierowanie",
                                      "duplikuje", "kopiuje deskryptor"])]),
         expect="`2>&1` kieruje stderr tam, gdzie w danej chwili wskazuje stdout. Kolejność ma znaczenie: "
                "najpierw `> out.log` ustawia stdout, więc `2>&1` duplikuje go do tego samego pliku.")
]


def fill() -> None:
    register(_T)
