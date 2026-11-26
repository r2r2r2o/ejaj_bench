"""c-napisy-dlugosc — C: długość napisu bez strlen

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-napisy-dlugosc", domain="c", kind="c", difficulty=2,
             title="C: długość napisu bez strlen",
             prompt=("Napisz program w C, który policzy długość napisu `\"localbench\"` **bez użycia "
                     "`strlen`** i wypisze `Dlugosc: 10`. Zwróć kod w ```c."),
             expected_stdout=["Dlugosc: 10"],
             forbid_in_code=["strlen"],
             max_tokens=400,
             solution='''#include <stdio.h>

    int main(void) {
        const char *s = "localbench";\\\n        int n = 0;\\\n        while (s[n] != '\\0') n++;\\\n        printf("Dlugosc: %d\\n", n);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
