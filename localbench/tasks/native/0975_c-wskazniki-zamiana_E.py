"""c-wskazniki-zamiana — C: zamiana przez wskaźniki

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-wskazniki-zamiana", domain="c", kind="c", difficulty=2,
             title="C: zamiana przez wskaźniki",
             prompt=("Napisz program w C z funkcją `void zamiana(int *a, int *b)`, która zamienia "
                     "wartości. Wypisz wynik dla a=3, b=7 w formacie `a=7 b=3`. Zwróć kod w ```c."),
             expected_stdout=["a=7 b=3"],
             max_tokens=400,
             solution='''#include <stdio.h>

    void zamiana(int *a, int *b) {
        int t = *a;
        *a = *b;
        *b = t;
    }

    int main(void) {
        int a = 3, b = 7;
        zamiana(&a, &b);
        printf("a=%d b=%d\\n", a, b);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
