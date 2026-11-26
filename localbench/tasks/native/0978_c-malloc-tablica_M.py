"""c-malloc-tablica — C: dynamiczna tablica (malloc/free)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-malloc-tablica", domain="c", kind="c", difficulty=3,
             title="C: dynamiczna tablica (malloc/free)",
             prompt=("Napisz program w C, który zaalokuje tablicę 5 intów przez `malloc`, wypełni ją "
                     "kwadratami indeksów (0,1,4,9,16), wypisze `0 1 4 9 16` w jednej linii i zwolni "
                     "pamięć przez `free`. Zwróć kod w ```c."),
             expected_stdout=["0 1 4 9 16"],
             max_tokens=450,
             solution='''#include <stdio.h>
    #include <stdlib.h>

    int main(void) {
        int *t = malloc(5 * sizeof(int));
        if (!t) return 1;
        for (int i = 0; i < 5; i++) t[i] = i * i;
        for (int i = 0; i < 5; i++) printf("%d%s", t[i], i == 4 ? "\\n" : " ");
        free(t);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
