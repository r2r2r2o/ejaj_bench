"""ml-v-selekcja-cech — ML: model z setką cech działa gorzej niż z dwudziestoma

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-v-selekcja-cech", domain="ml", difficulty=4,
             tags=["statyczna"],
             title="ML: model z setką cech działa gorzej niż z dwudziestoma",
             prompt=(
                 "Po dodaniu kolejnych zmiennych jakość modelu spadła, a na treningu nadal rośnie. "
                 "Wyjaśnij mechanizm i jak wybierać cechy w sposób powtarzalny."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nadmiern", "przeuczen", "przeucz", "overfit", "zapamiętyw", "zapamiet", "szum"],
                 ["walidacj", "walidacyjn", "testow", "odłożon", "odlozon", "niezależn", "niezalezn"],
                 ["selekcj", "wybór", "wybor", "redukcj", "współliniow", "wspolliniow", "korelacj"],
                 ["przycinan", "regularyzacj", "kary", "ogranicz", "liczba cech", "prostsz"],
             ]),
             solution=(
                 "To NADMIERNE DOPASOWANIE: zbyt wiele cech pozwala modelowi dopasować SZUM w "
                 "danych uczących, więc wynik na treningu rośnie, a na nowych danych spada. "
                 "Dodatkowo WSPÓŁLINIOWOŚĆ rozmywa wkład cech i utrudnia interpretację. "
                 "Powtarzalna selekcja: (1) oceniać na zbiorze WALIDACYJNYM/TESTOWYM "
                 "NIEZALEŻNYM od uczącego, nigdy na treningowym; (2) odsiać cechy na podstawie "
                 "wiedzy o procesie (niedostępne, przeciekowe, duplikaty); (3) usunąć silnie "
                 "skorelowane; (4) zastosować selekcję lub REGULARYZACJĘ z karą za liczbę "
                 "parametrów, a wynik potwierdzić powtórzoną walidacją krzyżową. Liczba cech ma "
                 "wynikać z pomiaru, nie z ambicji."
             ),
             expect="Nadmierne dopasowanie do szumu; ocena na niezależnym zbiorze, usuwanie współliniowych, regularyzacja.")
]


def fill() -> None:
    register(_T)
