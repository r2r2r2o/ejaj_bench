"""cpp-sort-lambda — C++: sortowanie z lambdą

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-sort-lambda", domain="cpp", kind="cpp", difficulty=3,
             title="C++: sortowanie z lambdą",
             prompt=("Napisz program w C++, który posortuje `std::vector<int>{5,2,8,1,9}` **malejąco** "
                     "używając `std::sort` z lambdą i wypisze `9 8 5 2 1`. Zwróć kod w ```cpp."),
             expected_stdout=["9 8 5 2 1"],
             max_tokens=700,
             # F0527: std::sort z lambdą, nie literał.
             require_all_in_code=["std::sort", "[]"],
             forbid_in_code=["9 8 5 2 1"],
             solution='''#include <algorithm>
    #include <iostream>
    #include <vector>

    int main() {
        std::vector<int> v{5, 2, 8, 1, 9};
        std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
        for (size_t i = 0; i < v.size(); i++)
            std::cout << v[i] << (i + 1 == v.size() ? "\\n" : " ");
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
