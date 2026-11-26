"""c-h-przeciek-o-jeden-bajt — C: rozmiar policzony o jeden bajt za mało (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-h-przeciek-o-jeden-bajt", domain="c", difficulty=3,
             tags=["edge"],
             title="C: rozmiar policzony o jeden bajt za mało (H)",
             prompt=(
                 "Kod robi `malloc(n * sizeof(int))`, potem kopiuje `n` elementów i dokłada jeden "
                 "terminator. Program działa poprawnie przez miesiące. Wyjaśnij, gdzie jest błąd, "
                 "jaki dokładnie mechanizm go ukrywa i co się w końcu stanie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["poza", "za bufor", "przekroczen", "wyjści", "wyjsci", "o jeden"],
                 ["terminator", "null", "zerowy", "sentinel", "dodatkowy"],
                 ["niezdefiniowan", "nieokreślon", "undefined", "ub w c"],
                 ["przydział", "przydzial", "alloc", "alokator", "fragmentacj", "wyrównan", "wyrownan",
                  "padding", "metadan"],
                 ["nadpis", "zepsuc", "uszkodz", "psuje", "zniszcz", "korup"],
             ]),
             solution=(
                 "Błąd: bufor ma miejsce na `n` elementów, a kod zapisuje `n+1` (PRECYZYJNIE "
                 "TERMINATOR). Zapis wychodzi POZA bufor — to ZACHOWANIE NIEZDEFINIOWANE, więc "
                 "kompilator nie musi nic zgłosić. Skąd pozorną poprawność: ALKOKATOR przydziela "
                 "bloki z zaokrągleniem WYRÓWNANIA (padding) i trzyma METADANE obok danych, więc "
                 "jeden bajt za buforem często trafia w nieużywane miejsce i nic się nie dzieje. "
                 "ALE nadpisanie tej przestrzeni NISZCZY metadane sąsiedniego bloku albo cudze "
                 "dane — skutek widać dopiero przy `free()` lub w całkiem innej części programu "
                 "(KORUPCJA odroczona). Rozwiązanie: przydzielać `n + 1` elementów, liczyć rozmiar "
                 "ze `sizeof(*ptr)` i pilnować mnożenia (przepełnienie `int` przy dużym `n`)."
             ),
             expect="Zapis n+1 elementów (terminator) poza bufor; padding/metadane alokatora ukrywają "
                    "błąd; nadpisanie niszczy metadane → korupcja ujawniona później.")
]


def fill() -> None:
    register(_T)
