"""v-top-c-sito — C: sito Eratostenesa do 100

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-c-sito", domain="c", difficulty=4,
             title="C: sito Eratostenesa do 100",
             prompt=(
                 "Napisz w C program, który wypisze LICZBĘ liczb pierwszych w zakresie 1..100 "
                 "(sitem Eratostenesa) oraz ostatnią z nich, w formacie:\n"
                 "`Liczb: <n>`\n`Ostatnia: <p>`\n"
                 "Odpowiedz w bloku ```c```."
             ),
             max_tokens=700,
             kind="c",
             expected_stdout=["Liczb: 25", "Ostatnia: 97"],
             tags=["code"],
             expect="25 liczb pierwszych do 100, ostatnia 97. Klasyczna pułapka: 1 nie jest "
                    "pierwsza, a sito musi startować od 2 (inaczej wychodzi 26).",
             solution='''```c
#include <stdio.h>
int main(void) {
    int sito[101] = {0};
    for (int i = 2; i * i <= 100; i++)
        if (!sito[i])
            for (int j = i * i; j <= 100; j += i) sito[j] = 1;
    int n = 0, ost = 0;
    for (int i = 2; i <= 100; i++) if (!sito[i]) { n++; ost = i; }
    printf("Liczb: %d\\nOstatnia: %d\\n", n, ost);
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
