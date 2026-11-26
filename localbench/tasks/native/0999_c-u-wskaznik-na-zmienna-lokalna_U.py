"""c-u-wskaznik-na-zmienna-lokalna — C: wskaźnik na zmienną lokalną, który „działa” (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-u-wskaznik-na-zmienna-lokalna", domain="c",
             difficulty=5,
             title="C: wskaźnik na zmienną lokalną, który „działa” (U)",
             prompt=(
                 "Funkcja `int *f(void) { int x = 42; return &x; }` zwraca adres zmiennej "
                 "lokalnej. Program ją woła, wypisuje wartość i NAJCZĘŚCIEJ dostaje 42. "
                 "Po dodaniu drugiego wywołania funkcji wypisuje śmieci. Kompilator bez "
                 "-Wall milczy. Wyjaśnij, dlaczego wartość bywa poprawna i dlaczego to nie "
                 "znaczy, że kod jest poprawny."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stos", "stosu", "ramk", "ramkę", "ramke", "stack"],
                 ["nieważn", "niewazn", "wisząc", "wiszący", "wiszacy", "dangling", "nie istnieje",
                  "po powrocie"],
                 ["przypad", "przypadk", "zbieg okolicznoś", "zbieg okolicznos", "niezdefiniowan",
                  "undefined"],
                 ["nadpisz", "nadpis", "nadpisa", "kolejne wywołanie", "kolejnego wywołania",
                  "zostanie użyte"],
                 ["static", "globaln", "global", "malloc", "alokacj", "przekaz wskaźnik"],
             ]),
             solution=(
                 "Zmienna lokalna żyje na STOSIE w RAMCE funkcji, która po POWROCIE jest "
                 "zwalniana — wskaźnik staje się WISZĄCY (dangling). Adres nadal wskazuje "
                 "miejsce w pamięci, które po prostu przestało być zarezerwowane dla tej "
                 "zmiennej. Wartość 42 widzisz dlatego, że nikt jeszcze tej pamięci nie "
                 "NADPISAŁ — to zbieg okoliczności, a nie gwarancja. Drugie wywołanie kładzie "
                 "na te same adresy nową ramkę i wtedy w tym miejscu leżą inne dane (albo "
                 "zapamiętany wskaźnik do miejsca zwolnionego), więc wypisujesz śmieci. "
                 "Formalnie jest to ZACHOWANIE NIEZDEFINIOWANE: kompilator może zrobić "
                 "cokolwiek, także zoptymalizować kod tak, że 42 nie pojawi się nigdy. "
                 "Kompilator bez `-Wall` milczy, bo składnia jest poprawna — to błąd semantyki, "
                 "a nie gramatyki. Poprawne rozwiązania: (1) `static int x = 42;` — czas życia "
                 "zmiennej przedłużony (uwaga: jeden egzemplarz, nie jest bezpieczny w "
                 "wątkach), (2) alokacja dynamiczna (`malloc`) i odpowiedzialność wołającego za "
                 "`free`, (3) najlepiej: wołający PRZEKAZUJE WSKAŹNIK do swojej zmiennej "
                 "(`void f(int *out)`), więc o czasie życia decyduje ten, kto zna kontekst. "
                 "Samo „u mnie działa” jest tu najgorszą możliwą informacją."
             ),
             expect="Wskaźnik do zwolnionej ramki stosu: dangling, niezdefiniowane zachowanie; "
                    "działa przypadkiem. static / malloc / przekazać wskaźnik.")
]


def fill() -> None:
    register(_T)
