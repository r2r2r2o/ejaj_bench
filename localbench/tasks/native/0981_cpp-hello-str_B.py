"""cpp-hello-str — C++: string i wypisanie (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-hello-str", domain="cpp", kind="cpp", difficulty=1,
             title="C++: string i wypisanie (banalne)",
             prompt=("Napisz program w C++, który wypisze `C++ dziala` używając `std::cout` "
                     "i `std::string`. Zwróć kod w ```cpp."),
             expected_stdout=["C++ dziala"],
             max_tokens=300,
             # F0527: sam stdout nie wystarcza — wymagane konstrukty z promptu.
             require_all_in_code=["std::string", "std::cout"],
             forbid_in_code=["printf", "puts("],
             solution='''#include <iostream>
    #include <string>

    int main() {
        std::string s = "C++ dziala";
        std::cout << s << std::endl;
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
