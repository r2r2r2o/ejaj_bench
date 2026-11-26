"""cpp-klasa-prostokat — C++: klasa z metodą const

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="cpp-klasa-prostokat", domain="cpp", kind="cpp", difficulty=2,
             title="C++: klasa z metodą const",
             prompt=("Zdefiniuj klasę `Prostokat` z polami `w`, `h` i metodą `int pole() const`. "
                     "Utwórz obiekt 4x5 i wypisz `Pole: 20`. Zwróć kod w ```cpp."),
             expected_stdout=["Pole: 20"],
             max_tokens=400,
             # F0527: wymagana klasa z metodą const, nie literał.
             require_all_in_code=["class Prostokat", "pole() const"],
             forbid_in_code=["Pole: 20"],
             solution='''#include <iostream>

    class Prostokat {
    public:
        int w, h;
        Prostokat(int w_, int h_) : w(w_), h(h_) {}
        int pole() const { return w * h; }
    };

    int main() {
        Prostokat p(4, 5);
        std::cout << "Pole: " << p.pole() << std::endl;
        return 0;
    }''')
]


def fill() -> None:
    register(_T)
