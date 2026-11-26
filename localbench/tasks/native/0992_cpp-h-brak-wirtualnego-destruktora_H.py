"""cpp-h-brak-wirtualnego-destruktora — C++: usunięcie przez wskaźnik klasy bazowej (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-h-brak-wirtualnego-destruktora", domain="cpp", difficulty=3,
             tags=["edge"],
             title="C++: usunięcie przez wskaźnik klasy bazowej (H)",
             prompt=(
                 "Klasa bazowa ma wirtualną metodę `rysuj()`, ale nie ma wirtualnego destruktora. "
                 "Obiekty pochodne są usuwane przez `delete` na wskaźniku typu bazowego. Wyjaśnij, "
                 "co dokładnie się dzieje i dlaczego to nie jest tylko wyciek."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # „destruktor", „wyciek" i „wirtualn" SĄ w treści zadania — grupy muszą
                 # wymagać SKUTKU (pominięty destruktor pochodnej, niezwolnione zasoby)
                 # i konkretnej poprawki (`virtual ~`), nie powtórzenia nazw
                 ["nie zostanie wywołan", "nie wywoła się", "nie wywola sie", "nie jest wywoływan",
                  "pominięty destruktor", "tylko destruktor klasy bazowej",
                  # F0528: warianty „w praktyce” bez klasy-pełnej
                  "tylko destruktor bazowy", "destruktor pochodnej nie", "nie wykona"],
                 ["niezdefiniowan", "nieokreślon", "undefined"],
                 ["zasob", "uchwyt", "zwolnienie", "nie zwolnione", "nie zwolnion"],
                 ["vtable", "tablic", "vptr", "wirtualn"],
                 ["virtual ~", "= default", "destruktor wirtualn"],
             ]),
             solution=(
                 "Usunięcie przez wskaźnik bazowy bez wirtualnego destruktora to ZACHOWANIE "
                 "NIEZDEFINIOWANE (undefined) — STANDARD NIE GWARANTUJE żadnego konkretnego "
                 "wyniku, więc nie ma przyrzeczonego „tylko bazowego”. W praktyce często woła "
                 "się tylko DESTRUKTOR KLASY BAZOWEJ, a destruktor klasy POCHODNEJ NIE ZOSTANIE "
                 "WYWOŁANY — wtedy nie zwalniają się ZASOBY trzymane przez pochodną (pliki, "
                 "UCHWYTY, inna pamięć) i to jest wyciek. Ale to obraz typowy, nie wyrok: przy "
                 "UB kompilator nie obiecuje nawet tego. Dlatego to nie jest „tylko wyciek” — "
                 "to błąd o nieokreślonych skutkach. Poprawnie: `virtual ~Baza() = default;` "
                 "w klasie bazowej (VTABLE i VPTR istnieją dzięki wirtualności). Reguła: klasa "
                 "z wirtualnymi metodami MUSI mieć wirtualny destruktor; jeśli nie ma — "
                 "destruktor chroniony i niepubliczny."
             ),
             expect="Woła się tylko destruktor bazowy → zasoby pochodnej nie zwolnione; to UB przy "
                    "delete przez wskaźnik bazowy; potrzebny virtual ~Baza() = default.")
]


def fill() -> None:
    register(_T)
