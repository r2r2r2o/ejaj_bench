"""cpp-pulapka-wektor-referencja — Pułapka C++: przekazywanie przez wartość vs referencję

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-pulapka-wektor-referencja", domain="cpp", kind="cpp", difficulty=3, tags=["edge"],
             title="Pułapka C++: przekazywanie przez wartość vs referencję",
             prompt=("Napisz program w C++ z dwiema funkcjami: `void przezWartosc(std::vector<int> v)` "
                     "i `void przezReferencje(std::vector<int> &v)`, obie dodają 99. Wywołaj obie na "
                     "wektorze {1} i wypisz rozmiary: `po wartosci: 1` oraz `po referencji: 2`."
                     " Zwróć kod w ```cpp."),
             expected_stdout=["po wartosci: 1", "po referencji: 2"],
             max_tokens=500,
             # F0527: obie funkcje z referencją, nie literały.
             require_all_in_code=["przezWartosc", "przezReferencje", "&"],
             forbid_in_code=["po wartosci: 1", "po referencji: 2"],
             solution='''#include <iostream>
    #include <vector>

    void przezWartosc(std::vector<int> v) { v.push_back(99); }
    void przezReferencje(std::vector<int> &v) { v.push_back(99); }

    int main() {
        std::vector<int> v{1};
        przezWartosc(v);
        std::cout << "po wartosci: " << v.size() << std::endl;\\\n        przezReferencje(v);\\\n        std::cout << "po referencji: " << v.size() << std::endl;
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
