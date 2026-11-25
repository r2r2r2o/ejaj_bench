"""Zadania z C i C++ — oceniane przez realną kompilację (gcc/g++) i uruchomienie.

Każde zadanie ma `solution` (wzorzec) i `expected_stdout`. Walidator przepuszcza wzorzec
przez ten sam test, więc nie da się dodać zadania z błędnym oczekiwaniem.
"""
from __future__ import annotations

from . import Task, register


def _code_task(key: str, lang: str, title: str, prompt: str, solution: str,
               expected: list[str], difficulty: int = 2, max_tokens: int = 500) -> Task:
    return Task(
        key=key, domain=lang, kind=lang, title=title, prompt=prompt,
        max_tokens=max_tokens, difficulty=difficulty,
        expected_stdout=expected, solution=solution,
        expect=f"Program wypisuje: {'; '.join(expected)}",
    )


# ------------------------------------------------------------------- C
def fill() -> None:
    register([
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
    }'''),
        Task(key="c-petla-suma", domain="c", kind="c", difficulty=1,
             title="C: suma pętli",
             prompt=("Napisz program w C, który policzy sumę liczb od 1 do 100 i wypisze ją "
                     "w formacie `Suma: 5050`. Zwróć kod w ```c."),
             expected_stdout=["Suma: 5050"],
             max_tokens=350,
             solution='''#include <stdio.h>

    int main(void) {
        int s = 0;
        for (int i = 1; i <= 100; i++) s += i;
        printf("Suma: %d\\n", s);
        return 0;
    }'''),
        Task(key="c-wskazniki-zamiana", domain="c", kind="c", difficulty=2,
             title="C: zamiana przez wskaźniki",
             prompt=("Napisz program w C z funkcją `void zamiana(int *a, int *b)`, która zamienia "
                     "wartości. Wypisz wynik dla a=3, b=7 w formacie `a=7 b=3`. Zwróć kod w ```c."),
             expected_stdout=["a=7 b=3"],
             max_tokens=400,
             solution='''#include <stdio.h>

    void zamiana(int *a, int *b) {
        int t = *a;
        *a = *b;
        *b = t;
    }

    int main(void) {
        int a = 3, b = 7;
        zamiana(&a, &b);
        printf("a=%d b=%d\\n", a, b);
        return 0;
    }'''),
        Task(key="c-tablica-max", domain="c", kind="c", difficulty=2,
             title="C: maksimum w tablicy",
             prompt=("Napisz program w C, który znajdzie maksimum tablicy `{4, -2, 9, 9, 1, 0}` "
                     "i wypisze `Maks: 9`. Zwróć kod w ```c."),
             expected_stdout=["Maks: 9"],
             max_tokens=400,
             solution='''#include <stdio.h>

    int main(void) {
        int t[] = {4, -2, 9, 9, 1, 0};
        int n = (int)(sizeof(t) / sizeof(t[0]));
        int m = t[0];
        for (int i = 1; i < n; i++) if (t[i] > m) m = t[i];
        printf("Maks: %d\\n", m);
        return 0;
    }'''),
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
    }'''),
        Task(key="c-malloc-tablica", domain="c", kind="c", difficulty=3,
             title="C: dynamiczna tablica (malloc/free)",
             prompt=("Napisz program w C, który zaalokuje tablicę 5 intów przez `malloc`, wypełni ją "
                     "kwadratami indeksów (0,1,4,9,16), wypisze `0 1 4 9 16` w jednej linii i zwolni "
                     "pamięć przez `free`. Zwróć kod w ```c."),
             expected_stdout=["0 1 4 9 16"],
             max_tokens=450,
             solution='''#include <stdio.h>
    #include <stdlib.h>

    int main(void) {
        int *t = malloc(5 * sizeof(int));
        if (!t) return 1;
        for (int i = 0; i < 5; i++) t[i] = i * i;
        for (int i = 0; i < 5; i++) printf("%d%s", t[i], i == 4 ? "\\n" : " ");
        free(t);
        return 0;
    }'''),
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
    }'''),
        Task(key="c-pulapka-dzielenie", domain="c", kind="c", difficulty=3, tags=["edge"],
             title="Pułapka C: dzielenie całkowite",
             prompt=("W C `7 / 2` to 3, a `7 % 2` to 1. Napisz program, który wypisze oba wyniki "
                     "w formacie `7/2=3 7%2=1` oraz **poprawny** wynik zmiennoprzecinkowy "
                     "w drugiej linii jako `7.0/2=3.50`. Użyj rzutowania. Zwróć kod w ```c."),
             expected_stdout=["7/2=3 7%2=1", "7.0/2=3.50"],
             max_tokens=450,
             # F0421: prompt wymaga rzutowania — wzorzec używa jawnego castu,
             # a grader wymaga go składniowo (sam poprawny stdout nie wystarcza).
             require_in_code=["(double)", "(float)"],
             solution='''#include <stdio.h>

    int main(void) {
        printf("7/2=%d 7%%2=%d\\n", 7 / 2, 7 % 2);\\\n        printf("7.0/2=%.2f\\n", (double)7 / 2);
        return 0;
    }'''),

    # ------------------------------------------------------------------- C++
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
    }'''),
        Task(key="cpp-vector-suma", domain="cpp", kind="cpp", difficulty=2,
             title="C++: vector i suma",
             prompt=("Napisz program w C++, który wypełni `std::vector<int>` liczbami 1..5, policzy "
                     "sumę (range-based for) i wypisze `Suma: 15`. Zwróć kod w ```cpp."),
             expected_stdout=["Suma: 15"],
             max_tokens=350,
             # F0527: liczyć (vector + pętla), nie wypisywać literał.
             require_all_in_code=["std::vector", "for"],
             forbid_in_code=["Suma: 15"],
             solution='''#include <iostream>
    #include <vector>

    int main() {
        std::vector<int> v{1, 2, 3, 4, 5};
        int s = 0;
        for (int x : v) s += x;
        std::cout << "Suma: " << s << std::endl;
        return 0;
    }'''),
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
    }'''),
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
    }'''),
        Task(key="cpp-unique-ptr", domain="cpp", kind="cpp", difficulty=3,
             title="C++: unique_ptr (RAII)",
             prompt=("Napisz program w C++, który utworzy `std::unique_ptr<int>` z wartością 42 "
                     "przez `std::make_unique`, wypisze `Wartosc: 42`, a następnie **przeniesie** "
                     "własność przez `std::move` do drugiego wskaźnika i wypisze `Po move: 42`."
                     " Zwróć kod w ```cpp."),
             expected_stdout=["Wartosc: 42", "Po move: 42"],
             max_tokens=450,
             # F0527: make_unique + move, nie literały.
             require_all_in_code=["make_unique", "std::move"],
             forbid_in_code=["Wartosc: 42", "Po move: 42"],
             solution='''#include <iostream>
    #include <memory>

    int main() {
        auto a = std::make_unique<int>(42);
        std::cout << "Wartosc: " << *a << std::endl;\\\n        std::unique_ptr<int> b = std::move(a);\\\n        std::cout << "Po move: " << *b << std::endl;
        return 0;
    }'''),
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
    }'''),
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
    }'''),
    ])
