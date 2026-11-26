"""c-petla-suma — C: suma pętli

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-petla-suma", domain="c", kind="c", difficulty=1,
             title="C: suma pętli",
             prompt=("Napisz program w C, który policzy sumę liczb od 1 do 100 i wypisze ją "
                     "w formacie `Suma: 5050`. Zwróć kod w ```c."),
             expected_stdout=["Suma: 5050"],
             max_tokens=350,
             solution='''#include <stdio.h>

    int main(void) {
        int s = 0;
        for (int i = 1; i <= 100; i++) s += i;
        printf("Suma: %d\\n", s);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
