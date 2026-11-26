"""cpp-mapa-czestosc — C++: std::map — częstości

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-mapa-czestosc", domain="cpp", kind="cpp", difficulty=3,
             title="C++: std::map — częstości",
             prompt=("Policz częstości znaków w napisie `\"aba\"` używając `std::map<char,int>` "
                     "i wypisz: `a=2` oraz `b=1` (rosnąco po znaku). Zwróć kod w ```cpp."),
             expected_stdout=["a=2", "b=1"],
             max_tokens=400,
             # F0527: liczyć mapą, nie wypisywać literałów.
             require_all_in_code=["std::map"],
             forbid_in_code=['"a=2"', '"b=1"'],
             solution='''#include <iostream>
    #include <map>
    #include <string>

    int main() {
        std::string s = "aba";\\\n        std::map<char, int> m;\\\n        for (char c : s) m[c]++;\\\n        for (const auto &kv : m) std::cout << kv.first << "=" << kv.second << std::endl;
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
