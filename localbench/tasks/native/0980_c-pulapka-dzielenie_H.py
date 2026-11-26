"""c-pulapka-dzielenie — Pułapka C: dzielenie całkowite

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-pulapka-dzielenie", domain="c", kind="c", difficulty=3, tags=["edge"],
             title="Pułapka C: dzielenie całkowite",
             prompt=("W C `7 / 2` to 3, a `7 % 2` to 1. Napisz program, który wypisze oba wyniki "
                     "w formacie `7/2=3 7%2=1` oraz **poprawny** wynik zmiennoprzecinkowy "
                     "w drugiej linii jako `7.0/2=3.50`. Użyj rzutowania. Zwróć kod w ```c."),
             expected_stdout=["7/2=3 7%2=1", "7.0/2=3.50"],
             max_tokens=450,
             # F0421: prompt wymaga rzutowania — wzorzec używa jawnego castu,
             # a grader wymaga go składniowo (sam poprawny stdout nie wystarcza).
             require_in_code=["(double)", "(float)"],
             solution='''#include <stdio.h>

    int main(void) {
        printf("7/2=%d 7%%2=%d\\n", 7 / 2, 7 % 2);\\\n        printf("7.0/2=%.2f\\n", (double)7 / 2);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
