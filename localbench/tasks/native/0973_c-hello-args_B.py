"""c-hello-args — C: argumenty i wypisanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="c-hello-args", domain="c", kind="c", difficulty=1,
             title="C: argumenty i wypisanie (banalne)",
             prompt=("Napisz program w C, który wypisze dokładnie dwie linie:\n"
                     "`Hello, C!` oraz `Liczba argumentów: 1`.\n"
                     "Użyj `printf`. Zwróć kod w ```c."),
             expected_stdout=["Hello, C!", "Liczba argumentów: 1"],
             max_tokens=350,
             solution='''#include <stdio.h>

    int main(int argc, char **argv) {
        (void)argv;
        printf("Hello, C!\\n");
        printf("Liczba argumentów: %d\\n", argc);
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
