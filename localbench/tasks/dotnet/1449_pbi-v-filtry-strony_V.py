"""pbi-v-filtry-strony — Power BI: filtr strony działa inaczej niż filtr wizualizacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-v-filtry-strony", domain="powerbi", difficulty=4,
             tags=["statyczna"],
             title="Power BI: filtr strony działa inaczej niż filtr wizualizacji",
             prompt=(
                 "Ten sam filtr ustawiony w innym miejscu daje różne wyniki w kartach "
                 "zbiorczych. Wyjaśnij, jak warstwy ograniczeń się przenikają i jak "
                 "zaprojektować raport, by liczby się zgadzały."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wizualizacj", "stron", "zasięg", "zasieg", "poziom raportu"],
                 ["nakład", "naklad", "przecin", "częśc wspóln", "czesc wspoln", "wspóln", "wspolna"],
                 ["kart", "agregacj", "liczona na"],
                 ["dokumentacj", "spójnośc testem", "spojnosc testem", "porównan liczb", "porownan liczb"],
             ]),
             solution=(
                 "Filtry nakładają się WARSTWOWO: raport, potem STRONA, potem WIZUALIZACJA — "
                 "każdy zawęża to, co robił poprzedni. Karta podsumowania zwykle NIE ma filtra "
                 "wizualizacji, więc pokazuje wynik szerszy niż tabela obok, gdzie filtr jest "
                 "nałożony — stąd rozbieżność. Projektowanie: (1) trzymać filtry na POZIOMIE "
                 "STRONY (albo wyżej), gdy mają dotyczyć całości, a filtry wizualizacji tylko dla "
                 "wyjątków; (2) dokumentować, co gdzie filtruje; (3) sprawdzać spójność TESTEM: "
                 "te same liczby w różnych miejscach powinny pochodzić z tej samej definicji "
                 "MIARY i tego samego kontekstu; (4) pamiętać, że interakcja między wizualizacjami "
                 "(kliknięcie) też dokłada filtr. Zasada: im mniej poziomów filtrowania, tym "
                 "mniej niespodzianek."
             ),
             expect="Filtry nakładają się warstwowo raport–strona–wizualizacja; trzymać je na stronie i dokumentować.")
]


def fill() -> None:
    register(_T)
