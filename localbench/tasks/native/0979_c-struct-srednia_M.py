"""c-struct-srednia — C: struktura i średnia

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-struct-srednia", domain="c", kind="c", difficulty=3,
             title="C: struktura i średnia",
             prompt=("Zdefiniuj `struct Punkt { double x, y; }`. Policz średnią współrzędną x "
                     "z trzech punktów (1,2), (3,4), (5,6) i wypisz z dwoma miejscami po kropce: "
                     "`Srednia x: 3.00`. Zwróć kod w ```c."),
             expected_stdout=["Srednia x: 3.00"],
             max_tokens=450,
             solution='''#include <stdio.h>

    struct Punkt { double x, y; };

    int main(void) {
        struct Punkt p[3] = {{1, 2}, {3, 4}, {5, 6}};
        double s = 0;
        for (int i = 0; i < 3; i++) s += p[i].x;
        printf("Srednia x: %.2f\\n", s / 3.0);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
