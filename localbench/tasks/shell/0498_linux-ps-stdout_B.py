"""linux-ps-stdout — Linux: stdout / stderr / exit

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-ps-stdout", domain="linux", difficulty=1, lang="pl", title="Linux: stdout / stderr / exit",
         prompt=("Co robią `>`, `>>`, `2>`, `2>&1` i `$?`? Podaj po jednym zdaniu na każde, w jednej linii każdy "
                 "punkt, format `X: opis`."),
         max_tokens=350,
         evaluator=kw([(">", ["nadpis", "obcina", "zastęp", "zastep", "tworzy"]),
                       (">>", ["dopis", "dodaje", "append", "na końcu", "na koncu"]),
                       ("2>", ["błęd", "bled", "stderr"]),
                       ("2>&1", ["stderr", "stdout", "połącz", "polacz", "łączy", "laczy"]),
                       ("$?", ["kod wyjścia", "kod wyjscia", "exit", "status", "poprzedni"])]),
         expect="> nadpisuje plik; >> dopisuje na końcu; 2> przekierowuje stderr; 2>&1 kieruje stderr tam, gdzie "
                "stdout; $? to kod wyjścia ostatniego polecenia.")
]


def fill() -> None:
    register(_T)
