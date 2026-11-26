"""c-tablica-max — C: maksimum w tablicy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-tablica-max", domain="c", kind="c", difficulty=2,
             title="C: maksimum w tablicy",
             prompt=("Napisz program w C, który znajdzie maksimum tablicy `{4, -2, 9, 9, 1, 0}` "
                     "i wypisze `Maks: 9`. Zwróć kod w ```c."),
             expected_stdout=["Maks: 9"],
             max_tokens=400,
             solution='''#include <stdio.h>

    int main(void) {
        int t[] = {4, -2, 9, 9, 1, 0};
        int n = (int)(sizeof(t) / sizeof(t[0]));
        int m = t[0];
        for (int i = 1; i < n; i++) if (t[i] > m) m = t[i];
        printf("Maks: %d\\n", m);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
