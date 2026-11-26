"""u-top-c-liczby-doskonale — C: liczby doskonałe do 10 000

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-c-liczby-doskonale", domain="c", difficulty=5,
             title="C: liczby doskonałe do 10 000",
             prompt=(
                 "Napisz w C program, który wypisze liczby doskonałe mniejsze od 10 000 "
                 "(liczba równa sumie swoich dzielników właściwych), każda w osobnej linii. "
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=800,
             kind="c",
             expected_stdout=["6", "28", "496", "8128"],
             tags=["code"],
             expect="6, 28, 496, 8128. Cztery liczby doskonałe poniżej 10 000. Częsty błąd: "
                    "wliczenie samej liczby do dzielników (wtedy każda liczba jest „doskonała”).",
             solution='''```c
#include <stdio.h>
int main(void) {
    for (int n = 2; n < 10000; n++) {
        int s = 1;
        for (int d = 2; d * d <= n; d++)
            if (n % d == 0) { s += d; if (d != n / d) s += n / d; }
        if (s == n) printf("%d\\n", n);
    }
    return 0;
}
```''')
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
